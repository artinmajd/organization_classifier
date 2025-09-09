# Contributing to Organization Classification

Thank you for your interest in contributing to this project! This document provides guidelines for contributing to the Organization Classification system.

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/your-username/org_classification_crewai.git
   cd org_classification_crewai
   ```
3. **Set up the development environment**:
   ```bash
   python setup.py
   # Edit .env with your API keys
   poetry install
   ```

## Development Workflow

### Making Changes

1. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes** following the coding standards below

3. **Test your changes**:
   ```bash
   python main.py --validate-only
   python main.py --test-mode
   ```

4. **Commit your changes**:
   ```bash
   git add .
   git commit -m "Add: brief description of your changes"
   ```

5. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Create a Pull Request** on GitHub

## Coding Standards

### Python Code Style

- Follow PEP 8 guidelines
- Use type hints where appropriate
- Write docstrings for functions and classes
- Keep functions focused and small
- Use meaningful variable and function names

### Code Organization

- Place new classification methods in appropriate directories (`name_based/` or `web_based/`)
- Update configuration in `config.py` for new settings
- Add command-line arguments in `main.py` for new features
- Update documentation for any new features

### Testing

- Test your changes with the sample data first
- Ensure all classification approaches work
- Validate configuration changes
- Test error handling scenarios

## Types of Contributions

### Bug Fixes

- Fix issues reported in the Issues section
- Include tests that reproduce the bug
- Ensure the fix doesn't break existing functionality

### New Features

- Add new classification methods
- Improve existing algorithms
- Add new utility functions
- Enhance configuration options

### Documentation

- Improve README.md
- Add code comments
- Create examples
- Update API documentation

### Performance Improvements

- Optimize existing code
- Reduce API calls
- Improve batch processing
- Memory usage optimizations

## Pull Request Guidelines

### Before Submitting

- [ ] Code follows the project's coding standards
- [ ] All tests pass
- [ ] Documentation is updated
- [ ] No sensitive information is included
- [ ] Changes are backward compatible (when possible)

### Pull Request Template

```markdown
## Description
Brief description of the changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement
- [ ] Other (please describe)

## Testing
- [ ] Tested with sample data
- [ ] All classification approaches work
- [ ] No breaking changes

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] No sensitive data included
```

## Reporting Issues

When reporting issues, please include:

1. **Description**: Clear description of the problem
2. **Steps to Reproduce**: Detailed steps to reproduce the issue
3. **Expected Behavior**: What you expected to happen
4. **Actual Behavior**: What actually happened
5. **Environment**: Python version, OS, dependencies
6. **Configuration**: Your configuration (without API keys)
7. **Error Messages**: Full error messages and stack traces

## Security

- **Never commit API keys or sensitive information**
- Report security vulnerabilities privately to the maintainer
- Follow responsible disclosure practices

## Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow
- Follow the project's mission and values

## Questions?

If you have questions about contributing:

1. Check existing Issues and Pull Requests
2. Create a new Issue with the "question" label
3. Contact the maintainer directly

Thank you for contributing to make this project better! 🎉
