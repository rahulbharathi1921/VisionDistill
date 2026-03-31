"""Security validation and input sanitization for EfficientVision."""

import os
import hashlib
import logging
from pathlib import Path
from typing import Dict, Any, List, Optional
import torch
from PIL import Image
import numpy as np

logger = logging.getLogger(__name__)


class SecurityValidator:
    """Validates security settings and inputs for EfficientVision."""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.security_config = config.get("security", {})
        
    def validate(self) -> bool:
        """Run all security validations."""
        validations = [
            self._validate_config,
            self._check_environment_variables,
            self._validate_data_paths,
            self._check_model_safety,
        ]
        
        for validation in validations:
            if not validation():
                return False
        
        logger.info("All security validations passed")
        return True
    
    def _validate_config(self) -> bool:
        """Validate configuration security settings."""
        try:
            # Check for dangerous settings
            if not self.security_config.get("validate_inputs", True):
                logger.warning("Input validation is disabled")
                
            max_size = self.security_config.get("max_file_size_mb", 100)
            if max_size > 500:
                logger.warning(f"Maximum file size ({max_size}MB) is very large")
                
            allowed_extensions = self.security_config.get("allowed_extensions", 
                                                          [".jpg", ".jpeg", ".png", ".bmp", ".tiff"])
            dangerous_extensions = [".exe", ".bat", ".sh", ".py", ".pth", ".pt"]
            for ext in dangerous_extensions:
                if ext in allowed_extensions:
                    logger.error(f"Dangerous extension {ext} is allowed")
                    return False
                    
            return True
            
        except Exception as e:
            logger.error(f"Config validation failed: {e}")
            return False
    
    def _check_environment_variables(self) -> bool:
        """Check that sensitive data is not hardcoded."""
        try:
            # Check for common hardcoded secrets patterns
            hardcoded_patterns = [
                "password=",
                "key=",
                "secret=",
                "token=",
                "api_key=",
            ]
            
            # Check in config
            config_str = str(self.config)
            for pattern in hardcoded_patterns:
                if pattern in config_str.lower():
                    logger.warning(f"Potential hardcoded secret pattern found: {pattern}")
                    
            return True
            
        except Exception as e:
            logger.error(f"Environment variable check failed: {e}")
            return False
    
    def _validate_data_paths(self) -> bool:
        """Validate data paths for security."""
        try:
            data_config = self.config.get("data", {})
            root_dir = data_config.get("root_dir", "./data")
            
            # Resolve path
            root_path = Path(root_dir).resolve()
            
            # Check for dangerous paths
            dangerous_paths = [
                "/etc",
                "/bin",
                "/usr",
                "/var",
                "/sys",
                "C:\\Windows",
                "C:\\Program Files",
            ]
            
            for dangerous in dangerous_paths:
                if str(root_path).startswith(dangerous):
                    logger.error(f"Data path is in dangerous location: {root_path}")
                    return False
                    
            # Check if path is writable
            if not os.access(root_path.parent, os.W_OK):
                logger.warning(f"Parent directory not writable: {root_path.parent}")
                
            return True
            
        except Exception as e:
            logger.error(f"Data path validation failed: {e}")
            return False
    
    def _check_model_safety(self) -> bool:
        """Check model loading safety."""
        try:
            if not self.security_config.get("verify_model_checksums", True):
                logger.warning("Model checksum verification is disabled")
                return True
                
            # Placeholder for model checksum verification
            # In production, implement checksum verification for downloaded models
            
            return True
            
        except Exception as e:
            logger.error(f"Model safety check failed: {e}")
            return False


class InputValidator:
    """Validates user inputs and data."""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.security_config = config.get("security", {})
        
    def validate_image(self, image_path: Path) -> bool:
        """Validate an image file for security."""
        try:
            # Check file extension
            allowed_extensions = self.security_config.get("allowed_extensions", 
                                                          [".jpg", ".jpeg", ".png", ".bmp", ".tiff"])
            if image_path.suffix.lower() not in allowed_extensions:
                logger.error(f"File extension not allowed: {image_path.suffix}")
                return False
                
            # Check file size
            max_size_mb = self.security_config.get("max_file_size_mb", 100)
            file_size_mb = image_path.stat().st_size / (1024 * 1024)
            if file_size_mb > max_size_mb:
                logger.error(f"File too large: {file_size_mb:.2f}MB > {max_size_mb}MB")
                return False
                
            # Try to open and validate image
            with Image.open(image_path) as img:
                img.verify()  # Verify image integrity
                
                # Check dimensions
                width, height = img.size
                if width > 10000 or height > 10000:
                    logger.warning(f"Very large image dimensions: {width}x{height}")
                    
                # Check mode
                if img.mode not in ["RGB", "L", "RGBA"]:
                    logger.warning(f"Unusual image mode: {img.mode}")
                    
            return True
            
        except Exception as e:
            logger.error(f"Image validation failed: {e}")
            return False
    
    def validate_tensor(self, tensor: torch.Tensor) -> bool:
        """Validate a tensor for security."""
        try:
            # Check for NaN or Inf
            if torch.isnan(tensor).any() or torch.isinf(tensor).any():
                logger.error("Tensor contains NaN or Inf values")
                return False
                
            # Check for extreme values
            max_val = tensor.abs().max().item()
            if max_val > 1e6:
                logger.warning(f"Tensor contains extreme values: {max_val}")
                
            # Check shape
            if len(tensor.shape) not in [3, 4]:  # CHW or BCHW
                logger.error(f"Unexpected tensor shape: {tensor.shape}")
                return False
                
            return True
            
        except Exception as e:
            logger.error(f"Tensor validation failed: {e}")
            return False


class ModelValidator:
    """Validates model files and checkpoints."""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        
    def verify_model_checksum(self, model_path: Path, expected_checksum: str) -> bool:
        """Verify model file checksum."""
        try:
            if not model_path.exists():
                logger.error(f"Model file not found: {model_path}")
                return False
                
            # Calculate SHA256 checksum
            sha256_hash = hashlib.sha256()
            with open(model_path, "rb") as f:
                for byte_block in iter(lambda: f.read(4096), b""):
                    sha256_hash.update(byte_block)
            
            calculated_checksum = sha256_hash.hexdigest()
            
            if calculated_checksum != expected_checksum:
                logger.error("Model checksum mismatch!")
                logger.error(f"Expected: {expected_checksum}")
                logger.error(f"Calculated: {calculated_checksum}")
                return False
                
            logger.info(f"Model checksum verified: {model_path}")
            return True
            
        except Exception as e:
            logger.error(f"Checksum verification failed: {e}")
            return False
    
    def validate_checkpoint(self, checkpoint_path: Path) -> bool:
        """Validate a PyTorch checkpoint file."""
        try:
            if not checkpoint_path.exists():
                logger.error(f"Checkpoint not found: {checkpoint_path}")
                return False
                
            # Try to load checkpoint with security flag
            checkpoint = torch.load(checkpoint_path, map_location="cpu", weights_only=True)
            
            # Check required keys
            required_keys = ["state_dict", "epoch", "config"]
            for key in required_keys:
                if key not in checkpoint:
                    logger.error(f"Missing key in checkpoint: {key}")
                    return False
                    
            # Validate state dict
            state_dict = checkpoint["state_dict"]
            if not isinstance(state_dict, dict):
                logger.error("Invalid state_dict type")
                return False
                
            # Check for suspicious keys
            suspicious_patterns = ["eval", "exec", "system", "shell"]
            for key in state_dict.keys():
                key_lower = key.lower()
                for pattern in suspicious_patterns:
                    if pattern in key_lower:
                        logger.warning(f"Suspicious key in checkpoint: {key}")
                        
            logger.info(f"Checkpoint validated: {checkpoint_path}")
            return True
            
        except Exception as e:
            logger.error(f"Checkpoint validation failed: {e}")
            return False
