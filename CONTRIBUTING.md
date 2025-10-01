# Contributing to Image Processing Tool

We love your input! We want to make contributing to this project as easy and transparent as possible.

## Development Process

1. Fork the repo and create your branch from `main`.
2. If you've added code that should be tested, add tests.
3. If you've changed APIs, update the documentation.
4. Ensure the test suite passes.
5. Make sure your code lints.
6. Issue that pull request!

## Pull Request Process

1. **Test your changes**: Run both `python test_components.py` and `python test_web_app.py`
2. **Update documentation**: Update README.md if you change functionality
3. **Follow coding style**: Match the existing code style and patterns
4. **Describe your changes**: Write a clear description of what your PR does

## Testing

### GUI Version Tests
```bash
python test_components.py
```

### Web Version Tests  
```bash
python test_web_app.py
```

### Manual Testing
- Test both GUI and web versions
- Try different image formats and sizes
- Test all processing combinations
- Verify mobile responsiveness (web version)

## Code Style

- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Comment complex logic
- Keep functions focused and concise

## Bug Reports

Great Bug Reports tend to have:

- A quick summary and/or background
- Steps to reproduce
  - Be specific!
  - Give sample code if you can
- What you expected would happen
- What actually happens
- Notes (possibly including why you think this might be happening)

## Feature Requests

We're open to new features! Please:

1. **Check existing issues** to avoid duplicates
2. **Explain the use case** - why would this feature be useful?
3. **Consider the scope** - keep features focused
4. **Think about implementation** - how might this work?

## Development Setup

1. **Clone your fork**:
   ```bash
   git clone https://github.com/your-username/image-processing-tool.git
   cd image-processing-tool
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run tests to verify setup**:
   ```bash
   python test_components.py
   python test_web_app.py
   ```

4. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Areas for Contribution

### High Priority
- **Performance optimization** for large image batches
- **Additional image formats** support
- **More watermark positioning options**
- **Batch configuration presets**
- **Progress persistence** across sessions

### Medium Priority  
- **Additional image effects** (blur, sharpen, etc.)
- **Metadata preservation** options
- **Custom font support** for watermarks
- **Image format conversion** tools
- **Cloud storage integration**

### Web Version Specific
- **Drag & drop improvements**
- **Real-time preview** of effects
- **User authentication** system
- **Batch download** management
- **API endpoints** for automation

### GUI Version Specific
- **Keyboard shortcuts**
- **Undo/redo functionality**
- **Batch preset management**
- **Image comparison** views
- **Progress resume** capability

## Documentation

Help improve our documentation:

- **README updates** for new features
- **Code comments** for complex functions  
- **Usage examples** for new capabilities
- **Troubleshooting guides** for common issues
- **API documentation** for web endpoints

## License

By contributing, you agree that your contributions will be licensed under the MIT License.