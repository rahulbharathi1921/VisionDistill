"""EfficientVision: Lightweight Computer Vision with Knowledge Distillation."""

__version__ = "1.0.0"
__author__ = "EfficientVision Contributors"
__license__ = "MIT"

from .data import *
from .models import *
from .training import *
from .evaluation import *
from .utils import *

__all__ = [
    # Data modules
    "CIFAR10Dataset",
    "ImageTransform",
    "DataLoaderFactory",
    # Model modules
    "ModelRegistry",
    "TeacherModel",
    "StudentModel",
    "DistillationLayer",
    # Training modules
    "DistillationTrainer",
    "KnowledgeDistillationLoss",
    "TrainingConfig",
    # Evaluation modules
    "ModelEvaluator",
    "Visualization",
    "Benchmark",
    # Utility modules
    "Logger",
    "ConfigLoader",
    "SecurityValidator",
]
