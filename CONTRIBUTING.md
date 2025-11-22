# Contributing to Clipboard Manager

## 📋 Table of Contents

- [Getting Started](#getting-started)
- [Development Process](#development-process)
- [How to Contribute](#how-to-contribute)
- [Style Guidelines](#style-guidelines)
- [Testing Guidelines](#testing-guidelines)
- [Commit Messages](#commit-messages)
- [Pull Request Process](#pull-request-process)

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Git
- Basic understanding of Python and rumps
- Familiarity with virtual environments

### Setting Up Your Development Environment

```bash
# Fork and clone the repository
git clone https://github.com/arog123/Clip-pad.git
cd Clip-pad

# Create a virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies (including dev tools)
make install-dev

# Run tests to ensure everything works
make test

# Start the application
make run
```

## 🔄 Development Process

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feat/<YOUR_FEATURE>`)
3. **Make** your changes
4. **Test** your changes thoroughly
5. **Commit** your changes with clear messages
6. **Push** to your fork
7. **Open** a Pull Request

## 🤝 How to Contribute

### Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates. When creating a bug report, include:

- **Clear title**: Concise description of the issue
- **Description**: Detailed explanation of the problem
- **Steps to reproduce**: Step-by-step instructions
- **Expected behavior**: What should happen
- **Actual behavior**: What actually happens
- **Environment**: Python version, etc.
- **Screenshots**: If applicable

**Bug Report Template:**

```markdown
**Description**
A clear description of the bug.

**To Reproduce**
1. Go to '...'
2. Click on '...'
3. See error

**Expected Behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment:**
- OS: [e.g., macOS 13.0]
- Python Version: [e.g., 3.11.0]
- Application Version: [e.g., 1.0.0]
```

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion:

- **Use a clear title**
- **Provide detailed description** of the suggested enhancement
- **Explain why** this enhancement would be useful
- **Provide examples** if applicable

### Code Contributions

#### Types of Contributions

- 🐛 **Bug fixes**
- ✨ **New features**
- 📝 **Documentation improvements**
- 🎨 **UI/UX enhancements**
- ⚡ **Performance improvements**
- 🧪 **Test coverage improvements**

#### Before You Start

1. Check if someone is already working on it
2. Discuss major changes in an issue first
3. Keep changes focused and atomic
4. Write tests for new features

## 📝 Style Guidelines

### Python Code Style

We follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) with some modifications:

- **Line length**: 100 characters maximum
- **Indentation**: 4 spaces (no tabs)
- **Quotes**: Use double quotes for strings
- **Imports**: Organized and grouped (stdlib, third-party, local)

### Documentation Style

- Use clear, concise language
- Include code examples where helpful
- Keep documentation up-to-date with code changes
- Use proper Markdown formatting

## 🧪 Testing Guidelines

### Writing Tests

- Write tests for all new features
- Update tests when modifying existing features
- Aim for high test coverage (>80%)
- Test edge cases and error conditions

### Running Tests

```bash
# Run all tests
make test

# Run with coverage
make test-coverage

# Run specific test
python -m pytest test_app.py::TestClassName::test_method -v
```

## 💬 Commit Messages

Write clear, descriptive commit messages following these guidelines:

### Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

### Examples

```bash
# Good commit messages
git commit -m "feat(ui): add search functionality to history window"
git commit -m "fix(clipboard): prevent duplicate entries in history"
git commit -m "docs(readme): update installation instructions"

# Bad commit messages
git commit -m "fixed stuff"
git commit -m "updates"
git commit -m "WIP"
```

## 🔀 Pull Request Process

### Before Submitting

1. **Update documentation** if needed
2. **Run all tests** and ensure they pass
3. **Format your code** with `make format`
4. **Check code quality** with `make lint`
5. **Update CHANGELOG.md** with your changes
6. **Ensure clean commit history**

### PR Title Format

```
<type>: <description>

Examples:
feat/chore/fix: <DESCRIPTIVE_EXPLANATION>
Contributes to/ Closes: #<ISSUE_NUMBER>
```

### PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update (None yet :) )

## Testing
- [ ] All tests pass
- [ ] New tests added
- [ ] Manual testing completed

## Checklist
- [ ] Code follows style PEP8
- [ ] Self-review completed
- [ ] Documentation updated (None yet, so please make if needed :) )
- [ ] No new warnings generated
- [ ] Tests added/updated
- [ ] Tests pass successfully
- [ ] CHANGELOG.md updated

### Review Process

1. Review required
2. All CI checks must pass (There aren't any yet :/ but make test should work)
3. Address review feedback promptly
4. Squash commits if requested
5. I will merge when approved

### After Your PR is Merged

- Delete your feature branch
- Update your fork
- Celebrate! 🎉

## 🏷️ Issue and PR Labels

- `bug`: Something isn't working
- `enhancement`: New feature or request
- `documentation`: Documentation improvements
- `good first issue`: Good for newcomers
- `help wanted`: Extra attention needed
- `question`: Further information requested
- `wontfix`: This will not be worked on
- `duplicate`: Duplicate issue or PR
- `priority-high`: High priority issue
- `priority-low`: Low priority issue

## 📞 Getting Help

- **Questions**: Open a GitHub issue with the `question` label

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

## 🙏 Thank You!

Your contributions make this project better for everyone. I appreciate your time and effort!

---

**Questions?** Feel free to reach out by opening an issue.