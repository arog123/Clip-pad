# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planned
- Cloud sync support
- Search functionality
- Image clipboard support
- Custom keyboard shortcuts
- Clipboard item categories/tags
- Encrypted storage option

## [0.1.0]

### Added
- 🎉 Initial release of Clipboard Manager
- Cross-platform support (macOS)
- Clipboard history tracking (up to 50 items by default)
- Menu bar icon for macOS
- Persistent storage of clipboard history
- Settings dialog for configuration
- Configurable maximum number of stored items (10-200)
- History window with list view
- Clear history functionality
- Automatic duplicate prevention
- JSON-based storage for history and configuration
- Comprehensive test suite
- PyInstaller build system
- Makefile for development workflow
- Complete documentation (README, CONTRIBUTING, BUILD)

### Technical Details
- Built with rumps for GUI
- Uses pyperclip for clipboard access
- Implements pynput for global hotkeys
- Stores data in ~/.clipboard_manager/
- Supports Unicode and multi-line text
- Monitors clipboard every 500ms
- Graceful error handling

### Known Issues
- No keyboard shortcuts
- Limited configuration options
- Basic UI only

**Data Location:**
- macOS: `~/.clipboard_manager/`

## Deprecations

None yet - this is the first release.

## Security

### Security Updates

No security vulnerabilities reported yet.

### Security Policy

Please report security vulnerabilities by opening a private security advisory on GitHub rather than creating a public issue.

## Links

- [GitHub Repository](https://github.com/arog123/Clip-pad)
- [Issue Tracker](https://github.com/arog123/Clip-pad/issues)

---