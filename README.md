# VisionDistill 🖼️

**Lightweight Computer Vision with Knowledge Distillation**

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)]()
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0%2B-red)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)]()

VisionDistill is a modular framework for training lightweight computer vision models using knowledge distillation. It compresses large, accurate teacher models into efficient student models suitable for edge devices while maintaining competitive accuracy.

## ✨ Features

- **Knowledge Distillation**: Teacher-student training with temperature scaling
- **Multiple Architectures**: ResNet, MobileNet, EfficientNet, Vision Transformers
- **Dataset Support**: CIFAR-10, CIFAR-100, ImageNet-Tiny, Custom datasets
- **Model Zoo**: Pre-trained models and configurations
- **Quantization**: Post-training and quantization-aware training
- **Visualization**: Grad-CAM, attention maps, feature visualizations
- **Security**: Input validation, model verification with safe checkpoint loading, secure data handling
- **Experiment Tracking**: MLflow, TensorBoard, WandB integration

## 🏗️ Architecture

```
VisionDistill/
├── config/           # Configuration files
├── src/             # Source code
│   ├── data/        # Data loaders and preprocessing
│   ├── models/      # Model definitions
│   ├── training/    # Training loops and distillation
│   ├── evaluation/  # Metrics and benchmarking
│   ├── utils/       # Utilities and helpers
│   └── main.py      # Main entry point
├── tests/           # Unit tests
├── notebooks/       # Jupyter notebooks
├── scripts/         # Training and evaluation scripts
└── docs/            # Documentation
```

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/VisionDistill.git
cd VisionDistill

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Basic Usage

```python
from src.main import main

# Train with default configuration
# python src/main.py --mode train

# Evaluate a trained model
# python src/main.py --mode eval --checkpoint model.pth

# Export model for deployment
# python src/main.py --mode export --checkpoint model.pth
```

### Training Example

```bash
# Train with default configuration
python src/main.py --config config/default.yaml --mode train

# Evaluate trained model
python src/main.py --mode eval --checkpoint checkpoints/best_model.pth
```

## 📊 Performance

| Teacher Model | Student Model | Dataset | Teacher Acc | Student Acc | Parameters ↓ | Speed ↑ |
|--------------|---------------|---------|------------|------------|-------------|---------|
| ResNet-50    | MobileNetV2   | CIFAR-10| 94.2%      | 92.8%      | 25.3M → 3.4M | 3.2x    |
| EfficientNet-B4 | MobileNetV3   | CIFAR-100| 85.1%    | 82.3%      | 19.3M → 5.4M | 2.8x    |
| ViT-Base     | MobileViT     | Tiny-ImageNet| 78.4%  | 75.2%      | 86M → 5.6M   | 4.1x    |

## 🔒 Security Features

- **Input Validation**: All inputs are validated before processing
- **Model Verification**: Checksum verification for downloaded models
- **Secure Checkpoint Loading**: Uses `weights_only=True` to prevent arbitrary code execution
- **Secure Data Loading**: Safe deserialization of datasets
- **Environment Variables**: No hardcoded secrets
- **Privacy Protection**: Local processing only by default
- **Dependency Scanning**: Regular security updates

## 📈 Advanced Features

### Quantization
```python
from src.training.quantization import QuantizationTrainer

# Quantization-aware training
quant_trainer = QuantizationTrainer(model, config)
quant_trainer.train()
quant_trainer.export_quantized()
```

### Model Interpretability
```python
from src.evaluation.visualization import visualize_attention

# Generate Grad-CAM visualizations
visualize_attention(model, image, class_idx=0)
```

### Edge Deployment
```bash
# Export to ONNX for cross-platform deployment
python src/main.py --mode export \
  --checkpoint checkpoints/student_model.pth \
  --output efficient_model.onnx

# Benchmark on edge device
python scripts/benchmark.py --model efficient_model.onnx --device cpu
```

## 🧪 Testing

```bash
# Run all tests
pytest tests/

# Run specific test module
pytest tests/test_models.py -v

# Run with coverage
pytest --cov=src tests/
```

## 📚 Documentation

- [API Reference](docs/api.md)
- [Configuration Guide](docs/configuration.md)
- [Model Zoo](docs/model_zoo.md)
- [Deployment Guide](docs/deployment.md)
- [Security Guidelines](docs/security.md)

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- PyTorch team for the amazing deep learning framework
- CIFAR-10/100 dataset creators
- The knowledge distillation research community
- All contributors and users

## 📧 Contact

For questions, issues, or suggestions:
- GitHub Issues: [Report a bug or request a feature](https://github.com/yourusername/VisionDistill/issues)

---

⭐ **Star us on GitHub if you find this project useful!** ⭐
