# Changelog

All notable changes to VisionDistill will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial release of VisionDistill
- Knowledge distillation framework for computer vision
- Support for multiple architectures (ResNet, MobileNet, EfficientNet, ViT)
- Dataset support for CIFAR-10, CIFAR-100, ImageNet-Tiny, and custom datasets
- Temperature-scaled distillation loss
- Model quantization support (post-training and QAT)
- Visualization tools (Grad-CAM, attention maps)
- Secure checkpoint loading with weights_only=True
- ONNX export for cross-platform deployment
- Experiment tracking integration (MLflow, WandB, TensorBoard)
- Comprehensive configuration system with YAML support

### Security
- Input validation for images and tensors
- Model checksum verification
- Secure checkpoint loading (weights_only=True)
- Secure path validation to prevent directory traversal
- Environment variable support for sensitive configuration
- No hardcoded secrets or credentials

## [1.0.0] - 2024-01-01

### Added
- Initial release

[Unreleased]: https://github.com/yourusername/VisionDistill/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/yourusername/VisionDistill/releases/tag/v1.0.0
