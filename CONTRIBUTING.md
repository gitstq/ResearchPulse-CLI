# Contributing to ResearchPulse-CLI

Thank you for your interest in contributing to ResearchPulse-CLI! 🎉

## 📋 Contribution Guidelines

### Getting Started

1. Fork the repository
2. Clone your fork locally
3. Create a new branch for your feature

```bash
git clone https://github.com/YOUR_USERNAME/ResearchPulse-CLI.git
cd ResearchPulse-CLI
git checkout -b feat/your-feature-name
```

### Development Setup

No additional setup needed — zero dependencies! Just run:

```bash
# Run tests
python tests/test_all.py

# Test CLI
python researchpulse.py --help
```

### Commit Convention

Please follow [Angular Commit Convention](https://www.conventionalcommits.org/):

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation update
- `refactor:` Code refactoring
- `test:` Test additions/updates
- `chore:` Maintenance tasks

### Pull Request Process

1. Ensure all tests pass (`python tests/test_all.py`)
2. Update documentation if needed
3. Submit PR with clear description

### Code Style

- Follow PEP 8
- Add docstrings to all functions/classes
- Keep functions focused and small
- Maintain zero external dependency principle

Thank you for your contributions! 🙏
