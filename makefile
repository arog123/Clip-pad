.PHONY: help install test build clean run dev lint format all

# Default Python interpreter
PYTHON := python3
PIP := $(PYTHON) -m pip

# Detect OS
ifeq ($(OS),Windows_NT)
    DETECTED_OS := Windows
    RM := del /Q /F
    RMDIR := rmdir /S /Q
    MKDIR := mkdir
    EXE := .exe
else
    DETECTED_OS := $(shell uname -s)
    RM := rm -f
    RMDIR := rm -rf
    MKDIR := mkdir -p
    EXE :=
endif

help: ## Show this help message
	@echo "Clipboard Manager - Makefile Commands"
	@echo "======================================"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "Detected OS: $(DETECTED_OS)"

install: ## Install all dependencies
	@echo "Installing dependencies..."
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt
	@echo "✓ Dependencies installed"

install-dev: install ## Install development dependencies
	@echo "Installing development dependencies..."
	$(PIP) install black flake8 mypy
	@echo "✓ Development dependencies installed"

test: ## Run tests
	@echo "Running tests..."
	$(PYTHON) -m pytest test_app.py -v --tb=short
	@echo "✓ Tests completed"

test-coverage: ## Run tests with coverage report
	@echo "Running tests with coverage..."
	$(PIP) install pytest-cov
	$(PYTHON) -m pytest test_app.py -v --cov=clipboard_manager --cov-report=html --cov-report=term
	@echo "✓ Coverage report generated in htmlcov/"

build: clean ## Build the application
	@echo "Building application..."
	$(PYTHON) build.py
	@echo "✓ Build completed"

clean: ## Clean build artifacts
	@echo "Cleaning build artifacts..."
ifeq ($(DETECTED_OS),Windows)
	@if exist build $(RMDIR) build
	@if exist dist $(RMDIR) dist
	@if exist __pycache__ $(RMDIR) __pycache__
	@if exist .pytest_cache $(RMDIR) .pytest_cache
	@if exist htmlcov $(RMDIR) htmlcov
	@if exist .coverage $(RM) .coverage
	@for %%f in (*.spec) do @if exist "%%f" $(RM) "%%f"
else
	$(RMDIR) build dist __pycache__ .pytest_cache htmlcov .coverage *.spec 2>/dev/null || true
endif
	@echo "✓ Cleaned"

run: ## Run the application (development mode)
	@echo "Starting Clipboard Manager..."
	$(PYTHON) app.py

dev: install run ## Install dependencies and run (quick start)

lint: ## Run code linting
	@echo "Running linters..."
	$(PYTHON) -m flake8 app.py --max-line-length=100 --ignore=E402,W503
	@echo "✓ Linting completed"

format: ## Format code with black
	@echo "Formatting code..."
	$(PYTHON) -m black app.py build.py test_app.py --line-length=100
	@echo "✓ Code formatted"

check: lint test ## Run linting and tests

all: install test build ## Install, test, and build

dist-package: build ## Create distributable package
	@echo "Creating distribution package..."
ifeq ($(DETECTED_OS),Darwin)
	@echo "Creating macOS .dmg (requires create-dmg)..."
	@if command -v create-dmg >/dev/null 2>&1; then \
		create-dmg --volname "Clipboard Manager" --window-pos 200 120 --window-size 600 400 --icon-size 100 --app-drop-link 450 185 dist/ClipboardManager.dmg dist/ClipboardManager.app; \
	else \
		echo "create-dmg not found. Install with: brew install create-dmg"; \
	fi
else ifeq ($(DETECTED_OS),Windows)
	@echo "Windows executable ready at: dist/ClipboardManager.exe"
	@echo "Consider using NSIS or Inno Setup to create an installer"
else
	@echo "Linux binary ready at: dist/ClipboardManager"
	@echo "Consider creating a .deb or .rpm package"
endif
	@echo "✓ Distribution package ready"

setup: ## First-time setup (install + test)
	@echo "Running first-time setup..."
	@$(MAKE) install
	@$(MAKE) test
	@echo ""
	@echo "✓ Setup complete! Run 'make run' to start the app or 'make build' to create executable"

info: ## Display project information
	@echo "Clipboard Manager Project Information"
	@echo "====================================="
	@echo "Python: $(shell $(PYTHON) --version)"
	@echo "OS: $(DETECTED_OS)"
	@echo "Working Directory: $(shell pwd)"
	@echo ""
	@echo "Project Files:"
	@echo "  - app.py (main application)"
	@echo "  - build.py (build script)"
	@echo "  - test_app.py (tests)"
	@echo "  - requirements.txt (dependencies)"
	@echo ""
	@echo "Use 'make help' to see all available commands"

# Aliases for common operations
quick-test: ## Run a quick test (no verbose)
	@$(PYTHON) -m pytest test_app.py --tb=short -q

rebuild: clean build ## Clean and rebuild

.DEFAULT_GOAL := help