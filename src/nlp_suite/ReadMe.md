# Creating and Publishing NLP-Suite: A Complete Guide

This comprehensive guide will walk you through creating your own Python package called `nlp-suite` that bundles all major NLP libraries, and publishing it to PyPI so others can install it with `pip install nlp-suite`.

## Table of Contents
1. [Understanding Key Concepts](#understanding-key-concepts)
2. [Project Structure Setup](#project-structure-setup)
3. [Poetry Configuration](#poetry-configuration)
4. [The pyproject.toml File](#the-pyprojecttoml-file)
5. [Dependency Management](#dependency-management)
6. [Package Code Structure](#package-code-structure)
7. [Testing Setup](#testing-setup)
8. [Code Coverage](#code-coverage)
9. [Codecov Integration](#codecov-integration)
10. [Alternative Tools: UV](#alternative-tools-uv)
11. [Building and Publishing](#building-and-publishing)
12. [Continuous Integration](#continuous-integration)
13. [Usage Examples](#usage-examples)
14. [Troubleshooting](#troubleshooting)

---

## Understanding Key Concepts

### What is a Python Package?
A **Python package** is a collection of Python modules (files) organized in a directory structure that can be installed and imported by other Python programs. Think of it like a toolbox that contains many tools (libraries) that others can use.

### Key Terms You Should Know:

- **PyPI (Python Package Index)**: The official repository where Python packages are stored and distributed. When you run `pip install package-name`, it downloads from PyPI.

- **Poetry**: A modern Python dependency management and packaging tool. It's like a smart assistant that handles installing libraries, managing versions, and building your package.

- **Dependencies**: Other packages your package needs to work. For example, if your package uses `numpy`, then `numpy` is a dependency.

- **Virtual Environment**: An isolated Python environment for your project. Think of it as a separate workspace where you can install packages without affecting your main Python installation.

- **Wheel**: A built-package format for Python. It's like a pre-compiled version of your package that installs faster.

- **Code Coverage**: A measure of how much of your code is tested by your test suite. If you have 80% coverage, it means 80% of your code lines are executed during testing.

- **CI/CD (Continuous Integration/Continuous Deployment)**: Automated processes that test and deploy your code when you make changes.

---

## Project Structure Setup

Your current structure is good! Let's understand what each part does:

```
CodePackage/
├── pyproject.toml          # Poetry configuration file (replaces setup.py)
├── README.md              # Project documentation
├── src/
│   └── codepackage/       # Your package source code
│       ├── __init__.py    # Makes this directory a Python package
│       └── ReadMe.md      # This file
└── tests/
    └── __init__.py        # Test files go here
```

### Why This Structure?

- **src/ layout**: This is a best practice that prevents accidentally importing your package from the source directory during development.
- **tests/ directory**: Keeps all your tests organized and separate from your main code.
- **pyproject.toml**: Modern Python projects use this instead of `setup.py`.

---

## Poetry Configuration

### Installing Poetry

If you haven't installed Poetry yet:

```powershell
# Install Poetry on Windows
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | python -
```

### Basic Poetry Commands

```powershell
# Initialize a new project (if starting fresh)
poetry new nlp-suite

# Install dependencies from pyproject.toml
poetry install

# Add a new dependency
poetry add numpy

# Add a development dependency (only needed for development, not for users)
poetry add --group dev pytest

# Activate virtual environment
poetry shell

# Run commands in the virtual environment
poetry run python your_script.py

# Build your package
poetry build

# Publish to PyPI
poetry publish
```

---

## The pyproject.toml File

The `pyproject.toml` file is the heart of your project configuration. It replaces the old `setup.py` file and is more modern and readable.

### Basic Structure Explanation

```toml
[build-system]
# Tells Python what tools to use to build your package
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"

[tool.poetry]
# Basic information about your package
name = "nlp-suite"
version = "0.1.0"
description = "A comprehensive NLP toolkit combining all major Python NLP libraries"
authors = ["Your Name <your.email@example.com>"]
readme = "README.md"
license = "MIT"
homepage = "https://github.com/yourusername/nlp-suite"
repository = "https://github.com/yourusername/nlp-suite"
keywords = ["nlp", "natural-language-processing", "machine-learning", "ai"]
classifiers = [
    "Development Status :: 3 - Alpha",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.8",
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
]

[tool.poetry.dependencies]
# Required dependencies - these get installed when users do "pip install nlp-suite"
python = "^3.8"

[tool.poetry.group.dev.dependencies]
# Development dependencies - only needed for development
pytest = "^7.0"
pytest-cov = "^4.0"
black = "^23.0"
flake8 = "^6.0"
```

### What Does setup.py Do? (And Why We Don't Need It)

**setup.py** was the traditional way to configure Python packages. It's a Python script that defined package metadata and dependencies. However, it had problems:

- **Security issues**: Running arbitrary Python code during installation
- **Complexity**: Required writing Python code for configuration
- **Inconsistency**: Different projects did things differently

**pyproject.toml** solves these problems by:
- Using a standard configuration format (TOML)
- Being more secure (no code execution)
- Providing better tooling support

**You don't need setup.py anymore** when using Poetry and pyproject.toml!

---

## Dependency Management

For your NLP suite, we'll organize dependencies into groups. This allows users to install only what they need.

### Complete pyproject.toml for NLP-Suite

```toml
[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"

[tool.poetry]
name = "nlp-suite"
version = "0.1.0"
description = "A comprehensive NLP toolkit combining all major Python NLP libraries"
authors = ["Your Name <your.email@example.com>"]
readme = "README.md"
license = "MIT"
packages = [{include = "nlp_suite", from = "src"}]

[tool.poetry.dependencies]
python = "^3.8"
# Core essentials that everyone gets
numpy = "^1.21.0"
pandas = "^1.3.0"
tqdm = "^4.62.0"

[tool.poetry.extras]
# Optional dependency groups
core = [
    "nltk",
    "spacy",
    "textblob",
    "stanza",
    "gensim"
]

deep-learning = [
    "transformers",
    "sentence-transformers",
    "torchtext",
    "tensorflow-text"
]

preprocessing = [
    "regex",
    "beautifulsoup4",
    "ftfy",
    "clean-text"
]

vectorization = [
    "scikit-learn",
    "fasttext"
]

topic-modeling = [
    "bertopic",
    "pyLDAvis"
]

sentiment = [
    "vaderSentiment"
]

translation = [
    "deep-translator",
    "translate"
]

speech = [
    "SpeechRecognition",
    "gTTS",
    "pyttsx3"
]

visualization = [
    "wordcloud",
    "matplotlib",
    "seaborn"
]

serving = [
    "fastapi",
    "flask",
    "onnxruntime",
    "gradio",
    "streamlit"
]

evaluation = [
    "seqeval",
    "evaluate"
]

# Convenience groups
all = [
    "nltk", "spacy", "textblob", "stanza", "gensim",
    "transformers", "sentence-transformers", "torchtext", "tensorflow-text",
    "regex", "beautifulsoup4", "ftfy", "clean-text",
    "scikit-learn", "fasttext",
    "bertopic", "pyLDAvis",
    "vaderSentiment",
    "deep-translator", "translate",
    "SpeechRecognition", "gTTS", "pyttsx3",
    "wordcloud", "matplotlib", "seaborn",
    "fastapi", "flask", "onnxruntime", "gradio", "streamlit",
    "seqeval", "evaluate"
]

[tool.poetry.group.dev.dependencies]
pytest = "^7.0"
pytest-cov = "^4.0"
black = "^23.0"
flake8 = "^6.0"
mypy = "^1.0"
```

### How Users Will Install Your Package

```bash
# Basic installation (only core utilities)
pip install nlp-suite

# Install with specific extras
pip install nlp-suite[core]
pip install nlp-suite[deep-learning]
pip install nlp-suite[core,visualization]

# Install everything
pip install nlp-suite[all]
```

---

## Package Code Structure

Let's create the actual package code. First, rename your package directory:

```powershell
# In your CodePackage directory
mv src/codepackage src/nlp_suite
```

### Create Main Package File

**src/nlp_suite/__init__.py**:
```python
"""
NLP Suite - A comprehensive collection of NLP tools and libraries.

This package provides easy access to major NLP libraries through a unified interface.
"""

__version__ = "0.1.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

# Core imports that are always available
import sys
from typing import Dict, List, Optional

def get_version() -> str:
    """Get the current version of nlp-suite."""
    return __version__

def list_available_tools() -> Dict[str, List[str]]:
    """List all available NLP tools organized by category."""
    tools = {
        "core": ["nltk", "spacy", "textblob", "stanza", "gensim"],
        "deep_learning": ["transformers", "sentence_transformers", "torchtext", "tensorflow_text"],
        "preprocessing": ["regex", "beautifulsoup4", "ftfy", "clean_text"],
        "vectorization": ["scikit_learn", "fasttext"],
        "topic_modeling": ["bertopic", "pyLDAvis"],
        "sentiment": ["vaderSentiment"],
        "translation": ["deep_translator", "translate"],
        "speech": ["SpeechRecognition", "gTTS", "pyttsx3"],
        "visualization": ["wordcloud", "matplotlib", "seaborn"],
        "serving": ["fastapi", "flask", "onnxruntime", "gradio", "streamlit"],
        "evaluation": ["seqeval", "evaluate"]
    }
    return tools

def check_installation(tool_name: str) -> bool:
    """Check if a specific NLP tool is installed."""
    try:
        __import__(tool_name)
        return True
    except ImportError:
        return False

# Lazy imports - only import when actually needed
class LazyImporter:
    """Lazy importer for optional dependencies."""
    
    def __init__(self, module_name: str, package_name: str = None):
        self.module_name = module_name
        self.package_name = package_name or module_name
        self._module = None
    
    def __getattr__(self, name):
        if self._module is None:
            try:
                self._module = __import__(self.module_name)
            except ImportError as e:
                raise ImportError(
                    f"The '{self.package_name}' package is required for this functionality. "
                    f"Install it with: pip install nlp-suite[{self._get_extra_name()}]"
                ) from e
        return getattr(self._module, name)
    
    def _get_extra_name(self) -> str:
        """Map package name to extra name."""
        mapping = {
            "nltk": "core",
            "spacy": "core",
            "transformers": "deep-learning",
            "beautifulsoup4": "preprocessing",
            # Add more mappings as needed
        }
        return mapping.get(self.package_name, "all")

# Create lazy importers for major libraries
nltk = LazyImporter("nltk")
spacy = LazyImporter("spacy")
transformers = LazyImporter("transformers")
```

### Create Utility Modules

**src/nlp_suite/utils.py**:
```python
"""Utility functions for NLP Suite."""

import sys
from typing import Dict, List, Optional, Any
import importlib

def safe_import(module_name: str, package_name: str = None) -> Optional[Any]:
    """Safely import a module, returning None if not available."""
    try:
        return importlib.import_module(module_name)
    except ImportError:
        if package_name:
            print(f"Warning: {package_name} is not installed. Install with: pip install {package_name}")
        return None

def get_installed_nlp_tools() -> Dict[str, bool]:
    """Get a dictionary of NLP tools and their installation status."""
    tools = {
        # Core NLP
        "nltk": safe_import("nltk") is not None,
        "spacy": safe_import("spacy") is not None,
        "textblob": safe_import("textblob") is not None,
        "stanza": safe_import("stanza") is not None,
        "gensim": safe_import("gensim") is not None,
        
        # Deep Learning
        "transformers": safe_import("transformers") is not None,
        "sentence_transformers": safe_import("sentence_transformers") is not None,
        "torchtext": safe_import("torchtext") is not None,
        "tensorflow_text": safe_import("tensorflow_text") is not None,
        
        # Preprocessing
        "beautifulsoup4": safe_import("bs4") is not None,
        "ftfy": safe_import("ftfy") is not None,
        "clean_text": safe_import("cleantext") is not None,
        
        # And so on for other categories...
    }
    return tools

def print_installation_report():
    """Print a report of installed vs missing NLP tools."""
    tools = get_installed_nlp_tools()
    installed = [name for name, status in tools.items() if status]
    missing = [name for name, status in tools.items() if not status]
    
    print("NLP Suite Installation Report")
    print("=" * 40)
    print(f"Installed tools ({len(installed)}):")
    for tool in installed:
        print(f"  ✓ {tool}")
    
    if missing:
        print(f"\nMissing tools ({len(missing)}):")
        for tool in missing:
            print(f"  ✗ {tool}")
        print("\nTo install missing tools, use:")
        print("  pip install nlp-suite[all]")
```

---

## Testing Setup

Testing ensures your package works correctly. **pytest** is the most popular Python testing framework.

### Why Testing Matters

- **Reliability**: Ensures your code works as expected
- **Confidence**: You can make changes knowing tests will catch problems
- **Documentation**: Tests show how your code should be used
- **User Trust**: Well-tested packages are more trustworthy

### Create Test Files

**tests/test_nlp_suite.py**:
```python
"""Tests for nlp-suite package."""

import pytest
import sys
from unittest.mock import patch, MagicMock

# Add src to path for testing
sys.path.insert(0, 'src')

import nlp_suite
from nlp_suite.utils import safe_import, get_installed_nlp_tools

def test_version():
    """Test that version is defined."""
    assert hasattr(nlp_suite, '__version__')
    assert isinstance(nlp_suite.__version__, str)
    assert len(nlp_suite.__version__) > 0

def test_get_version():
    """Test the get_version function."""
    version = nlp_suite.get_version()
    assert version == nlp_suite.__version__

def test_list_available_tools():
    """Test listing available tools."""
    tools = nlp_suite.list_available_tools()
    assert isinstance(tools, dict)
    assert "core" in tools
    assert "deep_learning" in tools
    assert isinstance(tools["core"], list)
    assert "nltk" in tools["core"]

def test_check_installation():
    """Test installation checking."""
    # Test with a module that should always be available
    assert nlp_suite.check_installation("sys") == True
    
    # Test with a module that probably doesn't exist
    assert nlp_suite.check_installation("nonexistent_module_12345") == False

def test_safe_import():
    """Test safe import function."""
    # Test importing a standard library module
    sys_module = safe_import("sys")
    assert sys_module is not None
    
    # Test importing a non-existent module
    none_module = safe_import("nonexistent_module_12345")
    assert none_module is None

@patch('builtins.print')
def test_print_installation_report(mock_print):
    """Test installation report printing."""
    from nlp_suite.utils import print_installation_report
    print_installation_report()
    mock_print.assert_called()

class TestLazyImporter:
    """Test the LazyImporter class."""
    
    def test_lazy_importer_existing_module(self):
        """Test lazy importer with existing module."""
        lazy_sys = nlp_suite.LazyImporter("sys")
        # This should work without raising an exception
        assert hasattr(lazy_sys, "path")
    
    def test_lazy_importer_missing_module(self):
        """Test lazy importer with missing module."""
        lazy_missing = nlp_suite.LazyImporter("nonexistent_module_12345", "fake-package")
        with pytest.raises(ImportError) as exc_info:
            _ = lazy_missing.some_attribute
        assert "fake-package" in str(exc_info.value)
        assert "pip install nlp-suite[" in str(exc_info.value)
```

**tests/conftest.py** (pytest configuration):
```python
"""Pytest configuration and fixtures."""

import pytest
import sys
from pathlib import Path

# Add src directory to Python path
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path))

@pytest.fixture
def sample_text():
    """Sample text for testing NLP functions."""
    return "This is a sample text for testing natural language processing tools."

@pytest.fixture
def sample_texts():
    """Multiple sample texts for testing."""
    return [
        "This is the first document.",
        "Here is another document for testing.",
        "Natural language processing is fascinating.",
        "Machine learning helps us understand text data."
    ]
```

### Running Tests

```powershell
# Install test dependencies
poetry install

# Run all tests
poetry run pytest

# Run tests with verbose output
poetry run pytest -v

# Run specific test file
poetry run pytest tests/test_nlp_suite.py

# Run tests and show coverage
poetry run pytest --cov=nlp_suite

# Run tests in parallel (faster)
poetry add --group dev pytest-xdist
poetry run pytest -n auto
```

---

## Code Coverage

**Code coverage** measures how much of your code is executed during testing. It's expressed as a percentage - if you have 90% coverage, it means 90% of your code lines were executed during tests.

### Why Coverage Matters

- **Quality Assurance**: Higher coverage usually means better-tested code
- **Find Untested Code**: Identifies parts of your code that might have bugs
- **Confidence**: High coverage gives confidence in your code quality
- **Professional Standard**: Most serious projects aim for 80%+ coverage

### Setting Up Coverage

Coverage is handled by **pytest-cov**, which we already added to our dev dependencies.

### Coverage Configuration

Add this to your `pyproject.toml`:

```toml
[tool.coverage.run]
source = ["src"]
omit = [
    "tests/*",
    "*/venv/*",
    "*/__pycache__/*"
]

[tool.coverage.report]
exclude_lines = [
    "pragma: no cover",
    "def __repr__",
    "raise AssertionError",
    "raise NotImplementedError",
    "if __name__ == .__main__.:"
]
show_missing = true
precision = 2

[tool.coverage.html]
directory = "htmlcov"
```

### Coverage Commands

```powershell
# Run tests with coverage report
poetry run pytest --cov=nlp_suite --cov-report=term-missing

# Generate HTML coverage report
poetry run pytest --cov=nlp_suite --cov-report=html

# Generate XML coverage report (for CI/CD)
poetry run pytest --cov=nlp_suite --cov-report=xml

# Set minimum coverage threshold (fail if below 80%)
poetry run pytest --cov=nlp_suite --cov-fail-under=80
```

---

## Codecov Integration

**Codecov** is a service that tracks your code coverage over time and integrates with GitHub. It shows you coverage reports, tracks changes, and can even comment on pull requests with coverage information.

### What is codecov.xml?

**codecov.xml** (also called `coverage.xml`) is an XML file that contains detailed coverage information in a standard format. This file is generated by pytest-cov and uploaded to Codecov to create visual reports.

### Setting Up Codecov

1. **Sign up at codecov.io** with your GitHub account
2. **Add your repository** to Codecov
3. **Get your Codecov token** from the repository settings

### Codecov Configuration

Create **codecov.yml** in your project root:

```yaml
# codecov.yml
coverage:
  status:
    project:
      default:
        target: 80%          # Fail if coverage drops below 80%
        threshold: 2%        # Allow 2% drop from previous coverage
    patch:
      default:
        target: 80%          # New code should have 80% coverage

comment:
  layout: "reach,diff,flags,tree"
  behavior: default
  require_changes: false
  require_base: no
  require_head: yes

ignore:
  - "tests/"               # Don't include test files in coverage
  - "docs/"
  - "examples/"
```

### GitHub Actions Integration

Create **.github/workflows/test.yml**:

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.8, 3.9, "3.10", "3.11"]

    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install Poetry
      uses: snok/install-poetry@v1
      with:
        version: latest
        virtualenvs-create: true
        virtualenvs-in-project: true
    
    - name: Load cached venv
      id: cached-poetry-dependencies
      uses: actions/cache@v3
      with:
        path: .venv
        key: venv-${{ runner.os }}-${{ matrix.python-version }}-${{ hashFiles('**/poetry.lock') }}
    
    - name: Install dependencies
      if: steps.cached-poetry-dependencies.outputs.cache-hit != 'true'
      run: poetry install --no-interaction --no-root
    
    - name: Install library
      run: poetry install --no-interaction
    
    - name: Run tests
      run: |
        poetry run pytest --cov=nlp_suite --cov-report=xml --cov-report=term-missing
    
    - name: Upload coverage to Codecov
      uses: codecov/codecov-action@v3
      with:
        token: ${{ secrets.CODECOV_TOKEN }}
        file: ./coverage.xml
        flags: unittests
        name: codecov-umbrella
        fail_ci_if_error: true
```

### Understanding the Coverage Report

When you run coverage, you'll see output like:

```
Name                      Stmts   Miss  Cover   Missing
-------------------------------------------------------
src/nlp_suite/__init__.py    45      3    93%   67-69
src/nlp_suite/utils.py       32      8    75%   45-52
-------------------------------------------------------
TOTAL                        77     11    86%
```

- **Stmts**: Total statements (lines of code)
- **Miss**: Statements not executed during tests
- **Cover**: Coverage percentage
- **Missing**: Line numbers that weren't executed

---

## Alternative Tools: UV

**UV** is a new, extremely fast Python package installer and resolver written in Rust. It's designed to be a drop-in replacement for pip and pip-tools.

### What Makes UV Special?

- **Speed**: 10-100x faster than pip for installing packages
- **Better Dependency Resolution**: More accurate than pip
- **Drop-in Replacement**: Works with existing requirements.txt files
- **Modern**: Built with modern Python packaging standards

### UV vs Poetry vs Pip

| Feature | UV | Poetry | Pip |
|---------|----|---------|----|
| Speed | ⚡ Extremely Fast | 🐌 Slow | 🐌 Slow |
| Dependency Resolution | ✅ Excellent | ✅ Excellent | ❌ Basic |
| Lock Files | ✅ Yes | ✅ Yes | ❌ No |
| Publishing | ❌ No | ✅ Yes | ❌ No |
| Virtual Envs | ✅ Yes | ✅ Yes | ❌ Manual |

### Installing and Using UV

```powershell
# Install UV
pip install uv

# Create virtual environment
uv venv

# Activate virtual environment (Windows)
.venv\Scripts\activate

# Install packages (much faster than pip)
uv pip install numpy pandas

# Install from requirements.txt
uv pip install -r requirements.txt

# Sync dependencies (like poetry install)
uv pip sync requirements.txt
```

### Using UV with Your Project

While Poetry is great for package development and publishing, you can use UV for faster dependency installation:

```powershell
# Export Poetry dependencies to requirements format
poetry export -f requirements.txt --output requirements.txt

# Use UV to install (much faster)
uv pip install -r requirements.txt

# For development dependencies
poetry export -f requirements.txt --dev --output requirements-dev.txt
uv pip install -r requirements-dev.txt
```

### When to Use Each Tool

- **Use Poetry**: For package development, publishing to PyPI, managing complex projects
- **Use UV**: For faster installations, CI/CD pipelines, simple dependency management
- **Use Both**: Export from Poetry, install with UV for best of both worlds

---

## Building and Publishing

Now let's build and publish your package to PyPI!

### Pre-Publishing Checklist

1. ✅ Package works locally
2. ✅ Tests pass
3. ✅ Good coverage (>80%)
4. ✅ Documentation is complete
5. ✅ Version number is set
6. ✅ PyPI account created

### Step 1: Create PyPI Account

1. Go to https://pypi.org/account/register/
2. Create account and verify email
3. Enable 2FA (two-factor authentication)
4. Generate API token:
   - Go to Account Settings → API tokens
   - Create token with "Entire account" scope
   - **Save this token securely!**

### Step 2: Configure Poetry for Publishing

```powershell
# Configure PyPI credentials (use your API token)
poetry config pypi-token.pypi your-api-token-here

# Alternatively, configure username/password
poetry config http-basic.pypi __token__ your-api-token-here
```

### Step 3: Build Your Package

```powershell
# Build the package (creates wheel and source distribution)
poetry build

# Check what was built
ls dist/
# You should see:
# nlp_suite-0.1.0-py3-none-any.whl
# nlp_suite-0.1.0.tar.gz
```

### Step 4: Test on TestPyPI First

TestPyPI is a test version of PyPI where you can practice publishing:

```powershell
# Add TestPyPI repository
poetry config repositories.testpypi https://test.pypi.org/legacy/

# Get TestPyPI token from https://test.pypi.org/
poetry config pypi-token.testpypi your-testpypi-token

# Publish to TestPyPI
poetry publish -r testpypi

# Test installation from TestPyPI
pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ nlp-suite
```

### Step 5: Publish to Real PyPI

```powershell
# Publish to PyPI
poetry publish

# Verify it worked
pip install nlp-suite
```

### Step 6: Update Version for Future Releases

```powershell
# Bump version (patch: 0.1.0 → 0.1.1)
poetry version patch

# Bump minor version (0.1.1 → 0.2.0)
poetry version minor

# Bump major version (0.2.0 → 1.0.0)
poetry version major

# Set specific version
poetry version 1.2.3
```

### Publishing Workflow

For each new release:

1. **Make changes** to your code
2. **Update tests** and ensure they pass
3. **Update documentation**
4. **Bump version**: `poetry version patch`
5. **Update CHANGELOG.md** with changes
6. **Build**: `poetry build`
7. **Publish**: `poetry publish`
8. **Tag release**: `git tag v0.1.1 && git push --tags`

---

## Continuous Integration

Set up GitHub Actions to automatically test and publish your package.

### Complete CI/CD Workflow

Create **.github/workflows/ci.yml**:

```yaml
name: CI/CD

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]
  release:
    types: [published]

jobs:
  test:
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [ubuntu-latest, windows-latest, macos-latest]
        python-version: [3.8, 3.9, "3.10", "3.11"]

    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install Poetry
      uses: snok/install-poetry@v1
      with:
        version: latest
        virtualenvs-create: true
        virtualenvs-in-project: true
    
    - name: Load cached venv
      id: cached-poetry-dependencies
      uses: actions/cache@v3
      with:
        path: .venv
        key: venv-${{ runner.os }}-${{ matrix.python-version }}-${{ hashFiles('**/poetry.lock') }}
    
    - name: Install dependencies
      if: steps.cached-poetry-dependencies.outputs.cache-hit != 'true'
      run: poetry install --no-interaction --no-root
    
    - name: Install library
      run: poetry install --no-interaction
    
    - name: Run linting
      run: |
        poetry run black --check .
        poetry run flake8 .
    
    - name: Run tests
      run: |
        poetry run pytest --cov=nlp_suite --cov-report=xml --cov-report=term-missing
    
    - name: Upload coverage to Codecov
      uses: codecov/codecov-action@v3
      with:
        token: ${{ secrets.CODECOV_TOKEN }}
        file: ./coverage.xml

  publish:
    needs: test
    runs-on: ubuntu-latest
    if: github.event_name == 'release' && github.event.action == 'published'
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: 3.9
    
    - name: Install Poetry
      uses: snok/install-poetry@v1
      with:
        version: latest
        virtualenvs-create: true
        virtualenvs-in-project: true
    
    - name: Build package
      run: poetry build
    
    - name: Publish to PyPI
      env:
        POETRY_PYPI_TOKEN_PYPI: ${{ secrets.PYPI_API_TOKEN }}
      run: poetry publish
```

### Required GitHub Secrets

In your GitHub repository settings, add these secrets:

1. **PYPI_API_TOKEN**: Your PyPI API token
2. **CODECOV_TOKEN**: Your Codecov token (if using Codecov)

---

## Usage Examples

Create example usage documentation for your users.

### Basic Usage

```python
# Basic installation check
import nlp_suite
print(f"NLP Suite version: {nlp_suite.get_version()}")

# Check what's installed
tools = nlp_suite.get_installed_nlp_tools()
for tool, installed in tools.items():
    status = "✓" if installed else "✗"
    print(f"{status} {tool}")

# Use lazy imports (only loads when needed)
# This won't fail even if transformers isn't installed
try:
    from nlp_suite import transformers
    # Use transformers here
    tokenizer = transformers.AutoTokenizer.from_pretrained('bert-base-uncased')
except ImportError as e:
    print(f"Transformers not available: {e}")
```

### Advanced Usage

```python
# Example NLP pipeline using multiple tools
import nlp_suite
from nlp_suite.utils import safe_import

def create_nlp_pipeline(text):
    """Create a comprehensive NLP analysis pipeline."""
    results = {}
    
    # Text preprocessing
    clean_text_lib = safe_import('cleantext')
    if clean_text_lib:
        results['cleaned'] = clean_text_lib.clean(text)
    
    # Sentiment analysis
    vader = safe_import('vaderSentiment')
    if vader:
        analyzer = vader.SentimentIntensityAnalyzer()
        results['sentiment'] = analyzer.polarity_scores(text)
    
    # Named entity recognition
    spacy = safe_import('spacy')
    if spacy:
        try:
            nlp = spacy.load('en_core_web_sm')
            doc = nlp(text)
            results['entities'] = [(ent.text, ent.label_) for ent in doc.ents]
        except OSError:
            results['entities'] = "spaCy model not downloaded"
    
    return results

# Usage
text = "Apple Inc. is looking at buying U.K. startup for $1 billion"
analysis = create_nlp_pipeline(text)
print(analysis)
```

---

## Troubleshooting

### Common Issues and Solutions

#### 1. Import Errors

**Problem**: `ModuleNotFoundError: No module named 'nlp_suite'`

**Solutions**:
```powershell
# Make sure you're in the right directory
cd C:\Users\SunilKumarPradhan\Desktop\CodePackage

# Install in development mode
poetry install

# Check if package is installed
poetry run python -c "import nlp_suite; print('Success!')"
```

#### 2. Poetry Not Found

**Problem**: `'poetry' is not recognized as an internal or external command`

**Solutions**:
```powershell
# Reinstall Poetry
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | python -

# Add to PATH (restart terminal after)
$env:PATH += ";$env:APPDATA\Python\Scripts"

# Use Poetry through Python module
python -m poetry --version
```

#### 3. Publishing Errors

**Problem**: `403 Forbidden` when publishing

**Solutions**:
```powershell
# Check if package name already exists on PyPI
# Try a different name like "nlp-suite-yourname"

# Verify API token
poetry config --list | findstr pypi

# Re-configure token
poetry config pypi-token.pypi your-new-token
```

#### 4. Test Failures

**Problem**: Tests fail in CI but work locally

**Solutions**:
```powershell
# Run tests in same environment as CI
poetry run pytest --tb=short -v

# Check Python version compatibility
poetry run python --version

# Install all dependencies
poetry install --no-dev
poetry install
```

#### 5. Dependency Conflicts

**Problem**: `SolverProblemError` during installation

**Solutions**:
```powershell
# Update Poetry
poetry self update

# Clear cache
poetry cache clear --all .

# Use more flexible version constraints
# In pyproject.toml, change "^1.0.0" to ">=1.0.0,<2.0.0"
```

### Performance Tips

1. **Use extras wisely**: Don't include heavy dependencies in base installation
2. **Lazy imports**: Only import when needed to reduce startup time
3. **Pin versions**: Use exact versions for reproducible builds
4. **Test thoroughly**: Test on multiple Python versions and platforms

### Getting Help

- **Poetry Documentation**: https://python-poetry.org/docs/
- **PyPI Help**: https://pypi.org/help/
- **Python Packaging Guide**: https://packaging.python.org/
- **GitHub Discussions**: Create discussions in your repository

---

## Summary

You now have a complete guide to creating and publishing your NLP Suite package! Here's what we covered:

### ✅ What You've Learned

1. **Package Structure**: Modern Python packaging with src/ layout
2. **Poetry**: Dependency management and publishing tool
3. **pyproject.toml**: Modern configuration format (replaces setup.py)
4. **Testing**: pytest for reliable code
5. **Coverage**: Measuring test completeness
6. **Codecov**: Tracking coverage over time
7. **UV**: Fast alternative for package installation
8. **CI/CD**: Automated testing and publishing
9. **Publishing**: Getting your package on PyPI

### 🚀 Next Steps

1. **Rename your package** from `codepackage` to `nlp_suite`
2. **Update pyproject.toml** with all the NLP dependencies
3. **Write comprehensive tests** for your package functionality
4. **Set up GitHub repository** with CI/CD workflows
5. **Publish to TestPyPI** first, then to real PyPI
6. **Create documentation** and usage examples
7. **Gather user feedback** and iterate

### 💡 Pro Tips for Success

- **Start small**: Begin with core dependencies, add more gradually
- **Test everything**: High test coverage = user confidence
- **Document well**: Good docs = more users
- **Version carefully**: Follow semantic versioning (semver.org)
- **Listen to users**: Respond to issues and feature requests
- **Stay updated**: Keep dependencies current and secure

Your NLP Suite package will be a valuable resource for the Python NLP community. Good luck with your project! 🎉

---

*Remember: Package development is iterative. Start with a minimal viable package and improve it based on user feedback.*