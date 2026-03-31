"""Training modules including knowledge distillation."""

from .distillation_trainer import DistillationTrainer, TrainingState
from .losses import KnowledgeDistillationLoss, CrossEntropyLoss, KLDivLoss
from .optimizer import OptimizerFactory, create_optimizer
from .scheduler import SchedulerFactory, create_scheduler
from .quantization import QuantizationTrainer, QuantizationConfig

__all__ = [
    \"DistillationTrainer\",
    \"TrainingState\",
    \"KnowledgeDistillationLoss\",
    \"CrossEntropyLoss\",
    \"KLDivLoss\",
    \"OptimizerFactory\",
    \"create_optimizer\",
    \"SchedulerFactory\",
    \"create_scheduler\",
    \"QuantizationTrainer\",
    \"QuantizationConfig\",
]"