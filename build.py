#!/usr/bin/env python3
"""
Build script for Clipboard Manager using PyInstaller
Supports both macOS and Windows builds
"""

import sys
import os
import shutil
import subprocess
from pathlib import Path
import platform


def clean_build_dirs():
    """Remove previous build artifacts"""
    dirs_to_clean = ['build', 'dist', '__pycache__']
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            print(f"Cleaning {dir_name}/...")
            shutil.rmtree(dir_name)
    
    # Remove spec files
    for spec_file in Path('.').glob('*.spec'):
        print(f"Removing {spec_file}...")
        spec_file.unlink()


def create_icon():
    """Create a simple icon file for the application"""
    # You can replace this with actual icon creation
    # For now, we'll just note that an icon should be provided
    print("Note: For production, add your own icon file (icon.ico for Windows, icon.icns for macOS)")


def build_app():
    """Build the application using PyInstaller"""
    system = platform.system()
    
    # Base PyInstaller command
    cmd = [
        'pyinstaller',
        '--name=ClipboardManager',
        '--onefile',
        '--windowed',  # No console window
        '--clean',
    ]
    
    # Platform-specific options
    if system == 'Darwin':  # macOS
        print("Building for macOS...")
        if os.path.exists('icon.icns'):
            cmd.append('--icon=icon.icns')
        # macOS-specific: create .app bundle
        cmd.extend([
            '--osx-bundle-identifier=com.clipboardmanager.app',
        ])
    elif system == 'Windows':
        print("Building for Windows...")
        if os.path.exists('icon.ico'):
            cmd.append('--icon=icon.ico')
    else:
        print("Building for Linux...")
    
    # Add hidden imports that PyInstaller might miss
    cmd.extend([
        '--hidden-import=pynput.keyboard',
        '--hidden-import=pynput.mouse',
        '--hidden-import=pyperclip',
    ])
    
    # Add the main script
    cmd.append('app.py')
    
    print(f"Running: {' '.join(cmd)}")
    
    try:
        subprocess.run(cmd, check=True)
        print("\n✓ Build completed successfully!")
        print(f"Executable location: dist/")
        
        # Display the output location
        if system == 'Darwin':
            print("  → dist/ClipboardManager.app")
        elif system == 'Windows':
            print("  → dist/ClipboardManager.exe")
        else:
            print("  → dist/ClipboardManager")
            
    except subprocess.CalledProcessError as e:
        print(f"\n✗ Build failed with error: {e}")
        sys.exit(1)


def create_dist_package():
    """Create a distributable package"""
    system = platform.system()
    dist_dir = Path('dist')
    
    if not dist_dir.exists():
        print("No dist directory found. Run build first.")
        return
    
    print("\nCreating distribution package...")
    
    # Create README for distribution
    readme_content = """# Clipboard Manager

## Installation

### macOS
1. Copy ClipboardManager.app to your Applications folder
2. Right-click and select "Open" the first time (to bypass Gatekeeper)
3. The app will start and appear in your menu bar

### Windows
1. Copy ClipboardManager.exe to your desired location
2. (Optional) Create a shortcut in your Startup folder to run on login
3. The app will start and appear in your system tray

## Usage

- **Keyboard Shortcut**: Ctrl+Shift+V (Windows) or Cmd+Shift+V (macOS)
- **Click**: Right-click the system tray/menu bar icon for options
- **Settings**: Configure maximum clipboard items via the Settings menu

## Uninstall

1. Quit the application
2. Delete the application file
"""
    
    readme_path = dist_dir / 'README.txt'
    with open(readme_path, 'w') as f:
        f.write(readme_content)
    
    print(f"✓ Created {readme_path}")


def main():
    """Main build process"""
    print("=" * 50)
    print("Clipboard Manager Build Script")
    print("=" * 50)
    print(f"Platform: {platform.system()}")
    print(f"Python: {sys.version}")
    print("=" * 50)
    
    # Check if main script exists
    if not os.path.exists('app.py'):
        print("Error: app.py not found!")
        sys.exit(1)
    
    # Build steps
    steps = [
        ("Cleaning build directories", clean_build_dirs),
        ("Checking for icon", create_icon),
        ("Building application", build_app),
        ("Creating distribution package", create_dist_package),
    ]
    
    for step_name, step_func in steps:
        print(f"\n[{step_name}]")
        try:
            step_func()
        except Exception as e:
            print(f"Error in {step_name}: {e}")
            sys.exit(1)
    
    print("\n" + "=" * 50)
    print("Build process completed!")
    print("=" * 50)


if __name__ == '__main__':
    main()