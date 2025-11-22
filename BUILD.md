# Build Documentation

This document provides comprehensive instructions for building Clip pad.

## 📋 Table of Contents

- [Prerequisites](#prerequisites)
- [Build Environment Setup](#build-environment-setup)
- [Building from Source](#building-from-source)
- [Build Customization](#build-customization)
- [Troubleshooting](#troubleshooting)
- [Distribution](#distribution)

## 🔧 Prerequisites

### Required Software

- **Python**: 3.8 or higher (3.10+ recommended)
- **pip**: Latest version
- **virtualenv**: For isolated environment
- **Git**: For cloning the repository
- **Make**: For using the Makefile (optional but recommended)

### Platform-Specific Requirements

#### macOS
```bash
# Install Xcode Command Line Tools
xcode-select --install

# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python@3.11

# Optional: For creating .dmg files
brew install create-dmg
```


## 🏗️ Build Environment Setup

### 1. Clone the Repository

```bash
git clone https://github.com/arog123/Clip-pad.git
cd Clip-pad
```

### 2. Create Virtual Environment

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Verify activation
which python  # Should show path inside venv/
```


### 3. Install Dependencies

```bash
# Upgrade pip
pip install --upgrade pip

# Install all dependencies
pip install -r requirements.txt

# Verify installation
pip list
```

### 4. Verify Installation

```bash
# Run tests to ensure everything is working
python -m pytest test_app.py -v

# Or using make
make test
```

## 🔨 Building from Source

### Quick Build (Using Make)

```bash
# Clean previous builds
make clean

# Build executable
make build

# Find output in dist/ directory
```

### Manual Build (Using Python)

```bash
# Clean previous builds
rm -rf build dist *.spec  # macOS/Linux
# or
rmdir /s build dist & del *.spec  # Windows

# Run build script
python build.py
```

### Build Output Locations

After successful build:
- `dist/ClipboardManager.app`

### macOS Build

#### Standard Build
```bash
# Activate virtual environment
source venv/bin/activate

# Build
make build

# Test the app
open dist/ClipboardManager.app
```

#### Creating .dmg Installer
```bash
# Install create-dmg
brew install create-dmg

# Build the app first
make build

# Create DMG
create-dmg \
  --volname "Clipboard Manager" \
  --window-pos 200 120 \
  --window-size 600 400 \
  --icon-size 100 \
  --app-drop-link 450 185 \
  dist/ClipboardManager.dmg \
  dist/ClipboardManager.app
```

#### Code Signing (for distribution)
```bash
# Sign the application
codesign --deep --force --sign "Developer ID Application: Your Name" \
  dist/ClipboardManager.app

# Verify signature
codesign --verify --verbose dist/ClipboardManager.app

# Notarize (requires Apple Developer account)
xcrun notarytool submit dist/ClipboardManager.dmg \
  --apple-id "your@email.com" \
  --password "app-specific-password" \
  --team-id "TEAM_ID"
```

#### Troubleshooting macOS

**"App is damaged" error:**
```bash
# Remove quarantine attribute
xattr -cr dist/ClipboardManager.app
```

**Accessibility permissions:**
- System Settings → Privacy & Security → Accessibility
- Add ClipboardManager.app to the list

Create spec file and build (similar to .deb process)

## ⚙️ Build Customization

### Custom Icon

Replace the default icon:

**macOS:**
```bash
# Create icon.icns from PNG
# Use an online converter or:
mkdir icon.iconset
sips -z 16 16     icon.png --out icon.iconset/icon_16x16.png
sips -z 32 32     icon.png --out icon.iconset/icon_16x16@2x.png
# ... (repeat for all sizes)
iconutil -c icns icon.iconset
```

### Build Options

Edit `build.py` to customize:

```python
# Change app name
'--name=CustomName'

# Add custom data files
'--add-data=path/to/file:destination'

# Exclude modules
'--exclude-module=module_name'

# Debug mode (shows console)
'--debug=all'
```

### PyInstaller Advanced Options

```bash
pyinstaller \
  --name=ClipboardManager \
  --onefile \
  --windowed \
  --icon=icon.ico \
  --add-data="assets:assets" \
  --hidden-import=module \
  --exclude-module=unused_module \
  --runtime-tmpdir=/tmp \
  --clean \
  app.py
```

## 🔍 Troubleshooting

### Common Issues

#### "Permission denied" on macOS
```bash
# Make executable
chmod +x dist/ClipboardManager
```

#### Import errors during build
```bash
# Add missing imports to build.py
'--hidden-import=missing_module'
```


### Build Logs

Check PyInstaller logs:
```bash
# Located in build/ directory
cat build/ClipboardManager/warn-ClipboardManager.txt
```

### Clean Build

If experiencing persistent issues:
```bash
# Complete clean
make clean
rm -rf venv/
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
make build
```

## 📦 Distribution

### Best Practices

1. **Test thoroughly** on target platform
2. **Create checksums** for downloads
3. **Sign executables** for security
4. **Provide installation instructions**
5. **Include LICENSE** and README

### Creating Release Artifacts

```bash
# Build for distribution
make build

# Create checksums
cd dist
sha256sum ClipboardManager > ClipboardManager.sha256  # macOS

# Create archive
tar -czf ClipboardManager-0.1.0-macos.tar.gz ClipboardManager.app  # macOS
```

## 📊 Build Performance

Typical build times:
- **macOS**: ~20 seconds

Executable sizes:
- **macOS**: ~40-50 MB

## 🔄 Continuous Integration

Example GitHub Actions workflow:

```yaml
name: Build

on: [push, pull_request]

jobs:
  build:
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [macos-latest]
        python-version: [3.8, 3.9, '3.10', 3.11]
    
    steps:
    - uses: actions/checkout@v3
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    - name: Run tests
      run: |
        pytest
    - name: Build
      run: |
        python build.py
```

## 📚 Additional Resources

- [PyInstaller Manual](https://pyinstaller.org/en/stable/)
- [Rumps Documentation](https://pypi.org/project/rumps/)
- [Python Packaging Guide](https://packaging.python.org/)

---

**Questions?** Open an issue