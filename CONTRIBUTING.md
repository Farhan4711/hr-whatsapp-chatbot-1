# Contributing to HR WhatsApp Chatbot

Thank you for your interest in contributing to this project! This document provides guidelines and information for contributors.

## How to Contribute

### 1. Fork and Clone
```bash
git clone https://github.com/your-username/hr-whatsapp-chatbot.git
cd hr-whatsapp-chatbot
```

### 2. Set Up Development Environment
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install -r requirements-dev.txt  # If available
```

### 3. Create a Branch
```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

### 4. Make Changes
- Follow the existing code style
- Add tests for new features
- Update documentation as needed
- Ensure all tests pass

### 5. Test Your Changes
```bash
# Run the test suite
python test_setup.py

# Run the application locally
python app.py

# Test with WhatsApp (if configured)
```

### 6. Commit and Push
```bash
git add .
git commit -m "Add: brief description of changes"
git push origin feature/your-feature-name
```

### 7. Create a Pull Request
- Go to the GitHub repository
- Click "New Pull Request"
- Fill out the PR template
- Wait for review

## Code Style Guidelines

### Python
- Follow PEP 8 style guide
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions small and focused
- Use type hints where appropriate

### Example:
```python
def validate_email(email: str) -> bool:
    """
    Validate email format.
    
    Args:
        email (str): Email address to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    if not email or not isinstance(email, str):
        return False
    
    # Validation logic here
    return True
```

## Project Structure

```
hr-whatsapp-chatbot/
├── app.py                 # Main Flask application
├── whatsapp_bot.py        # WhatsApp API integration
├── conversation_manager.py # Conversation flow logic
├── google_sheets.py       # Google Sheets integration
├── validators.py          # Data validation functions
├── config.py              # Configuration management
├── requirements.txt       # Python dependencies
├── tests/                 # Test files
├── docs/                  # Additional documentation
└── README.md              # Project documentation
```

## Areas for Contribution

### 🐛 Bug Fixes
- Fix existing issues
- Improve error handling
- Enhance validation

### ✨ New Features
- Multi-language support
- Advanced analytics
- Integration with other HR systems
- Enhanced file handling
- Better user interface

### 📚 Documentation
- Improve README
- Add code comments
- Create tutorials
- Update setup guides

### 🧪 Testing
- Add unit tests
- Integration tests
- Performance tests
- End-to-end tests

### 🔧 DevOps
- CI/CD pipeline
- Docker support
- Kubernetes deployment
- Monitoring improvements

## Reporting Issues

### Before Creating an Issue
1. Check existing issues
2. Search closed issues
3. Verify the issue still exists
4. Gather relevant information

### Issue Template
```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. Scroll down to '....'
4. See error

**Expected behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment:**
- OS: [e.g. Windows, macOS, Linux]
- Python version: [e.g. 3.8, 3.9]
- Browser: [e.g. Chrome, Firefox]

**Additional context**
Any other context about the problem.
```

## Pull Request Guidelines

### PR Template
```markdown
## Description
Brief description of changes.

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Tests pass locally
- [ ] New tests added (if applicable)
- [ ] Manual testing completed

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] No breaking changes (or documented)
```

## Development Setup

### Prerequisites
- Python 3.7+
- Git
- WhatsApp Business API access (for testing)
- Google Cloud Project (for testing)

### Environment Variables
Create a `.env` file for development:
```env
WHATSAPP_TOKEN=your_test_token
WHATSAPP_PHONE_NUMBER_ID=your_test_phone_id
WHATSAPP_VERIFY_TOKEN=test_verify_token
GOOGLE_CREDENTIALS_FILE=test_credentials.json
GOOGLE_SHEET_ID=your_test_sheet_id
DEBUG=True
```

## Code Review Process

1. **Automated Checks**: CI/CD pipeline runs tests
2. **Peer Review**: At least one reviewer required
3. **Testing**: Manual testing on staging environment
4. **Approval**: Maintainer approval required
5. **Merge**: Squash and merge preferred

## Release Process

1. Update version numbers
2. Update CHANGELOG.md
3. Create release branch
4. Run full test suite
5. Create GitHub release
6. Deploy to production

## Community Guidelines

### Be Respectful
- Use welcoming and inclusive language
- Be respectful of differing viewpoints
- Accept constructive criticism gracefully

### Be Constructive
- Focus on what is best for the community
- Show empathy towards other community members
- Help others learn and grow

### Be Professional
- Keep discussions on-topic
- Use clear and concise language
- Follow the project's code of conduct

## Getting Help

- **Documentation**: Check README and setup guides
- **Issues**: Search existing issues or create new ones
- **Discussions**: Use GitHub Discussions for questions
- **Email**: Contact maintainers directly for sensitive issues

## Recognition

Contributors will be recognized in:
- CONTRIBUTORS.md file
- Release notes
- Project documentation
- GitHub contributors page

Thank you for contributing to HR WhatsApp Chatbot! 🚀
