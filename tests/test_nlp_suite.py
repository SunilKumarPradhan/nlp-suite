"""Tests for nlp_suite package."""

import pytest
import sys
from io import StringIO


def test_package_import():
    """Test that the package can be imported."""
    import nlp_suite
    assert nlp_suite.__version__ == "0.1.0"
    assert nlp_suite.__author__ == "Sunil Kumar Pradhan"
    assert nlp_suite.__email__ == "sunilkumarweb47@gmail.com"


def test_show_available_extras(capsys):
    """Test that show_available_extras runs and produces output."""
    import nlp_suite
    
    nlp_suite.show_available_extras()
    captured = capsys.readouterr()
    
    assert "NLP Suite - Available Installation Options" in captured.out
    assert "core" in captured.out
    assert "deep-learning" in captured.out
    assert "pip install nlp-suite[all]" in captured.out


def test_check_installed():
    """Test that check_installed returns expected structure."""
    import nlp_suite
    
    # Capture output to avoid cluttering test output
    old_stdout = sys.stdout
    sys.stdout = StringIO()
    
    try:
        installed = nlp_suite.check_installed()
    finally:
        sys.stdout = old_stdout
    
    assert isinstance(installed, dict)
    assert "core" in installed
    assert "deep-learning" in installed
    
    # Each value should be a list
    for extra_name, packages in installed.items():
        assert isinstance(packages, list)


def test_get_package_info():
    """Test package info function."""
    import nlp_suite
    
    info = nlp_suite.get_package_info()
    
    assert info["name"] == "nlp-suite"
    assert info["version"] == "0.1.0"
    assert info["author"] == "Sunil Kumar Pradhan"
    assert info["total_extras"] > 0
    assert info["total_packages"] > 0


def test_available_extras_structure():
    """Test AVAILABLE_EXTRAS has correct structure."""
    import nlp_suite
    
    extras = nlp_suite.AVAILABLE_EXTRAS
    
    # Check it's a dict
    assert isinstance(extras, dict)
    
    # Check required extras exist
    required_extras = ["core", "deep-learning", "preprocessing"]
    for extra in required_extras:
        assert extra in extras
        assert "packages" in extras[extra]
        assert "description" in extras[extra]
        assert isinstance(extras[extra]["packages"], list)
        assert isinstance(extras[extra]["description"], str)


def test_get_import_name():
    """Test the internal import name mapping function."""
    import nlp_suite
    
    # Test some known mappings
    assert nlp_suite._get_import_name("SpeechRecognition") == "speech_recognition"
    assert nlp_suite._get_import_name("beautifulsoup4") == "bs4"
    assert nlp_suite._get_import_name("scikit-learn") == "sklearn"
    
    # Test regular package name
    assert nlp_suite._get_import_name("numpy") == "numpy"
    assert nlp_suite._get_import_name("some-package") == "some_package"


def test_python_version_check():
    """Test that Python version check works."""
    # This test should pass since we're running it
    import nlp_suite
    # If we get here, version check passed
    assert True


def test_dunder_all():
    """Test that __all__ contains expected items."""
    import nlp_suite
    
    expected_items = [
        "__version__",
        "show_available_extras", 
        "check_installed",
        "get_package_info",
        "AVAILABLE_EXTRAS"
    ]
    
    for item in expected_items:
        assert item in nlp_suite.__all__
        assert hasattr(nlp_suite, item)


def test_package_constants():
    """Test that package constants are properly defined."""
    import nlp_suite
    
    # Test metadata constants
    assert isinstance(nlp_suite.__version__, str)
    assert isinstance(nlp_suite.__author__, str)
    assert isinstance(nlp_suite.__email__, str)
    assert isinstance(nlp_suite.__license__, str)
    assert isinstance(nlp_suite.__description__, str)
    
    # Test they're not empty
    assert nlp_suite.__version__ != ""
    assert nlp_suite.__author__ != ""
    assert nlp_suite.__email__ != ""


def test_convenience_imports():
    """Test that convenience imports work without errors."""
    import nlp_suite
    
    # These might be None if packages aren't installed, but shouldn't error
    numpy_available = hasattr(nlp_suite, 'numpy') and nlp_suite.numpy is not None
    pandas_available = hasattr(nlp_suite, 'pandas') and nlp_suite.pandas is not None
    
    # Just verify they exist as attributes (even if None)
    assert hasattr(nlp_suite, 'numpy')
    assert hasattr(nlp_suite, 'pandas')