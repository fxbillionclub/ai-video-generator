# 🤝 Contributing to AI Video Generator

Thank you for your interest in contributing!

## How to Contribute

### 1. Fork the Repository

Click the "Fork" button on GitHub to create your own copy.

### 2. Clone Your Fork

```bash
git clone https://github.com/YOUR_USERNAME/ai-video-generator.git
cd ai-video-generator
```

### 3. Create a Branch

```bash
git checkout -b feature/amazing-feature
```

### 4. Make Your Changes

- Write clean, well-documented code
- Follow existing code style
- Test your changes

### 5. Commit Your Changes

```bash
git commit -m "Add amazing feature"
```

### 6. Push to GitHub

```bash
git push origin feature/amazing-feature
```

### 7. Open a Pull Request

Go to the original repository and click "New Pull Request".

---

## Development Setup

### Prerequisites

- Python 3.8+
- Git
- FFmpeg

### Setup Development Environment

```bash
# Clone the repo
git clone https://github.com/yourusername/ai-video-generator.git
cd ai-video-generator

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or: venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Install dev dependencies
pip install pytest pytest-cov flake8

# Run tests
pytest

# Run the app
python src/video_agent_full.py
```

---

## Code Style

- Use meaningful variable names
- Add comments for complex logic
- Follow PEP 8 guidelines
- Keep functions focused and small

```python
# Good
def generate_video(prompt, style, duration):
    """Generate video from prompt with specified style."""
    pass

# Bad
def gen(p, s, d):
    pass
```

---

## Testing

Write tests for new features:

```python
def test_video_generation():
    """Test video generation with sample prompt."""
    # Arrange
    prompt = "A beautiful sunset"
    
    # Act
    result = generate_video(prompt)
    
    # Assert
    assert result.success == True
```

Run tests:
```bash
pytest tests/
```

---

## Reporting Issues

- Check for existing issues first
- Provide detailed information
- Include error logs
- Specify your OS and Python version

---

## Pull Request Guidelines

1. **Clear Title**: Summarize the change
2. **Description**: Explain what and why
3. **Screenshots**: For UI changes
4. **Tests**: Include tests for new features
5. **Documentation**: Update docs if needed

---

## Questions?

- Open an issue for bugs
- Start a discussion for questions
- Check existing issues first

---

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
