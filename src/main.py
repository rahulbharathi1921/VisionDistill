"""Main entry point for EfficientVision training and evaluation."""

import argparse
import os
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.utils.logger import setup_logging
from src.utils.config_loader import load_config
from src.utils.security import SecurityValidator
from src.training.distillation_trainer import DistillationTrainer
from src.evaluation.benchmark import ModelBenchmark


def main() -> None:
    """Main function for EfficientVision.
    
    This function handles command line arguments, loads configuration,
    validates security settings, and runs training or evaluation.
    """
    parser = argparse.ArgumentParser(
        description="EfficientVision: Lightweight Computer Vision with Knowledge Distillation"
    )
    parser.add_argument(
        "--config",
        type=str,
        default="config/default.yaml",
        help="Path to configuration file"
    )
    parser.add_argument(
        "--mode",
        type=str,
        choices=["train", "eval", "benchmark", "export"],
        default="train",
        help="Operation mode"
    )
    parser.add_argument(
        "--checkpoint",
        type=str,
        default=None,
        help="Path to model checkpoint for evaluation or export"
    )
    parser.add_argument(
        "--output",
        type=str,
        default=None,
        help="Output path for exported model"
    )
    parser.add_argument(
        "--device",
        type=str,
        default="auto",
        help="Device to use (auto, cuda, cpu)"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging"
    )
    
    args = parser.parse_args()
    
    # Setup logging
    log_level = "DEBUG" if args.verbose else "INFO"
    logger = setup_logging(log_level=log_level)
    
    logger.info(f"Starting EfficientVision in {args.mode} mode")
    logger.info(f"Using configuration: {args.config}")
    
    # Load configuration
    config = load_config(args.config)
    
    # Validate security settings
    security_validator = SecurityValidator(config)
    if not security_validator.validate():
        logger.error("Security validation failed. Exiting.")
        sys.exit(1)
    
    # Set device
    if args.device != "auto":
        config["training"]["device"] = args.device
    
    if args.mode == "train":
        # Training mode
        trainer = DistillationTrainer(config)
        trainer.train()
        trainer.evaluate()
        
    elif args.mode == "eval":
        # Evaluation mode
        if not args.checkpoint:
            logger.error("Checkpoint path required for evaluation mode")
            sys.exit(1)
            
        trainer = DistillationTrainer(config)
        trainer.load_checkpoint(args.checkpoint)
        metrics = trainer.evaluate()
        
        logger.info("\nEvaluation Results:")
        for metric, value in metrics.items():
            logger.info(f"  {metric}: {value:.4f}")
        
    elif args.mode == "benchmark":
        # Benchmark mode
        benchmark = ModelBenchmark(config)
        if args.checkpoint:
            benchmark.load_model(args.checkpoint)
        
        results = benchmark.run()
        benchmark.print_results(results)
        
    elif args.mode == "export":
        # Export mode
        if not args.checkpoint:
            logger.error("Checkpoint path required for export mode")
            sys.exit(1)
            
        trainer = DistillationTrainer(config)
        trainer.load_checkpoint(args.checkpoint)
        
        output_path = args.output or f"exported_model_{args.checkpoint.stem}"
        trainer.export_model(output_path, format="onnx")
        
        logger.info(f"Model exported to {output_path}")
    
    logger.info("EfficientVision completed successfully")


if __name__ == "__main__":
    main()
