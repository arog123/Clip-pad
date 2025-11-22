# Clip-pad
A configurable clipboard for your copied items.

# 📋 Clipboard Manager

A powerful, mac os clipboard history manager with system tray integration and keyboard shortcuts.

![Platform](https://img.shields.io/badge/platform-macOS)
![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## ✨ Features

- 📝 **Clipboard History**: Automatically tracks up to 50 clipboard items (configurable)
- 🖼️ **System Tray Integration**: Lives in your menu bar (macOS)
- 💾 **Persistent Storage**: Remembers your clipboard history between sessions
- ⚙️ **Configurable**: Adjust the number of items stored via settings
- 🚀 **Lightweight**: Minimal resource usage, runs silently in the background
- 🔒 **Private**: All data stored locally on your machine

## 🖼️ Screenshots

### History Window
View and manage your clipboard history with an intuitive interface.

### System Tray Menu
Quick access to all features from your system tray or menu bar.

## 📦 Installation

### Option 1: Run from Source

```bash
# Clone the repository
git clone https://github.com/arog123/Clip-pad.git
cd Clip-pad

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

### Option 2: Build Executable

```bash
# Setup and build
make setup
make build

# Run the executable
# macOS: open dist/ClipboardManager.app
```

## 🚀 Quick Start

1. **Launch** the application - it will appear in your system tray/menu bar
2. **Copy** text as you normally would - it's automatically saved
4. **Click** any item to copy it back to your clipboard


## 🎨 Usage

### Opening History
- Left-click system tray icon

### Copying Items
- Click any item in the history window
- Paste the item as usual

### Settings
- Click tray icon → "Settings"
- Adjust maximum number of stored items (10-200)
- Changes take effect immediately

### Clearing History
- Open history window
- Click "Clear History" button

Files:
- `history.json` - Your clipboard history
- `config.json` - Application settings

## 🛠️ Development

### Prerequisites
- Python 3.8 or higher
- pip package manager
- virtualenv (recommended)

### Setup Development Environment

```bash
# Clone and enter directory
git clone https://github.com/arog123/Clip-pad.git
cd Clip-pad

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
make install-dev

# Run tests
make test

# Run application
make run
```

### Available Make Commands

```bash
make help           # Show all available commands
make install        # Install dependencies
make test           # Run test suite
make build          # Build executable
make clean          # Remove build artifacts
make run            # Run in development mode
make lint           # Check code quality
make format         # Format code
make all            # Install, test, and build
```

See [BUILD.md](BUILD.md) for detailed build instructions.

## 🧪 Testing

```bash
# Run all tests
make test

# Run with coverage report
make test-coverage

# Quick test (less verbose)
make quick-test
```

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details on:
- Submitting pull requests
- Coding standards

## 📝 Changelog

See [CHANGELOG.md](CHANGELOG.md) for a detailed history of changes.

## 🐛 Known Issues

- **macOS Ventura+**: May require granting accessibility permissions on first run

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [rumps](https://pypi.org/project/rumps/) (Only works on mac)
- [pyperclip](https://github.com/asweigart/pyperclip) for clipboard access
- [pynput](https://github.com/moses-palmer/pynput) for global hotkeys
- [PyInstaller](https://www.pyinstaller.org/) for creating executables

## 💬 Support

- 🐛 **Bug Reports**: [Open an issue](https://github.com/arog123/Clip-pad/issues)
- 💡 **Feature Requests**: [Submit an enhancement](https://github.com/arog123/Clip-pad/issues)

## 🗺️ Roadmap

- [ ] Cloud sync support
- [ ] Search functionality
- [ ] Clipboard item categories/tags
- [ ] Image clipboard support
- [ ] Encrypted storage option
- [ ] Custom keyboard shortcuts
- [ ] Multiple clipboard profiles

Made by [Adam Rogers](https://github.com/arog123)