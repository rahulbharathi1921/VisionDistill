"""Model definitions and registry."""

from .registry import ModelRegistry, get_model
from .teacher_models import TeacherModel, ResNetTeacher, EfficientNetTeacher, ViTTeacher
from .student_models import StudentModel, MobileNetStudent, EfficientNetStudent, MobileViTStudent
from .distillation_layer import DistillationLayer, AttentionTransfer, HintLoss

__all__ = [
    \"ModelRegistry\",
    \"get_model\",
    \"TeacherModel\",
    \"ResNetTeacher\",
    \"EfficientNetTeacher\",
    \"ViTTeacher\",
    \"StudentModel\",
    \"MobileNetStudent\",
    \"EfficientNetStudent\",
    \"MobileViTStudent\",
    \"DistillationLayer\",
    \"AttentionTransfer\",
    \"HintLoss\",
]"