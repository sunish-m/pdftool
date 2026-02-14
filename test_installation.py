"""
Quick test script to verify the toolkit installation and basic functionality.
"""

import sys
import os
from pathlib import Path

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    os.system('chcp 65001 > nul')
    sys.stdout.reconfigure(encoding='utf-8')

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from utils.logger import setup_logger
from utils.validators import ValidationError

# Setup logger
logger = setup_logger('test', log_file='test.log')


def test_imports():
    """Test that all modules can be imported."""
    print("Testing imports...")
    
    try:
        from converters.pdf_to_gdocs import PDFToGoogleDocsConverter
        from converters.pdf_to_docx import PDFToWordConverter
        from converters.pdf_merger import PDFMerger
        from utils.auth import GoogleAuthManager
        from utils.validators import validate_pdf_file, validate_output_path
        from utils.logger import setup_logger
        
        print("✓ All modules imported successfully")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False


def test_validators():
    """Test validation utilities."""
    print("\nTesting validators...")
    
    try:
        from utils.validators import validate_output_path, ValidationError
        
        # Test output path validation
        output_path = validate_output_path('test_output.docx', extension='.docx')
        print(f"✓ Output path validation works: {output_path}")
        
        # Test invalid extension
        try:
            validate_output_path('test.txt', extension='.docx')
            print("✗ Should have raised ValidationError for wrong extension")
            return False
        except ValidationError:
            print("✓ Correctly raises ValidationError for wrong extension")
        
        return True
    except Exception as e:
        print(f"✗ Validator test failed: {e}")
        return False


def test_logger():
    """Test logging functionality."""
    print("\nTesting logger...")
    
    try:
        from utils.logger import setup_logger, get_logger
        
        # Create a test logger
        test_logger = setup_logger('test_logger', log_file='test_logger.log')
        test_logger.info("Test info message")
        test_logger.debug("Test debug message")
        test_logger.warning("Test warning message")
        
        # Get existing logger
        same_logger = get_logger('test_logger')
        
        print("✓ Logger works correctly")
        return True
    except Exception as e:
        print(f"✗ Logger test failed: {e}")
        return False


def test_converters_initialization():
    """Test that converters can be initialized."""
    print("\nTesting converter initialization...")
    
    try:
        from converters.pdf_to_docx import PDFToWordConverter
        from converters.pdf_merger import PDFMerger
        
        # Initialize converters (no credentials needed for these)
        word_converter = PDFToWordConverter()
        print("✓ PDFToWordConverter initialized")
        
        pdf_merger = PDFMerger()
        print("✓ PDFMerger initialized")
        
        # Google Docs converter requires credentials, so we just test import
        from converters.pdf_to_gdocs import PDFToGoogleDocsConverter
        print("✓ PDFToGoogleDocsConverter class available")
        
        return True
    except Exception as e:
        print(f"✗ Converter initialization failed: {e}")
        return False


def test_cli_help():
    """Test that CLI help works."""
    print("\nTesting CLI...")
    
    try:
        import subprocess
        
        result = subprocess.run(
            [sys.executable, 'main.py', '--help'],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if result.returncode == 0 and 'PDF Conversion' in result.stdout:
            print("✓ CLI help works")
            return True
        else:
            print("✗ CLI help failed")
            return False
    except Exception as e:
        print(f"✗ CLI test failed: {e}")
        return False


def check_dependencies():
    """Check if all required dependencies are installed."""
    print("\nChecking dependencies...")
    
    required_packages = [
        'pypdf',
        'pdf2docx',
        'google.auth',
        'googleapiclient',
        'click',
        'colorama',
        'tqdm'
    ]
    
    missing = []
    
    for package in required_packages:
        try:
            __import__(package.replace('.', '_'))
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package} - NOT INSTALLED")
            missing.append(package)
    
    if missing:
        print(f"\n⚠ Missing packages: {', '.join(missing)}")
        print("Run: pip install -r requirements.txt")
        return False
    else:
        print("\n✓ All dependencies installed")
        return True


def main():
    """Run all tests."""
    print("="*60)
    print("PDF Conversion Toolkit - Installation Test")
    print("="*60)
    
    tests = [
        ("Dependencies", check_dependencies),
        ("Imports", test_imports),
        ("Validators", test_validators),
        ("Logger", test_logger),
        ("Converters", test_converters_initialization),
        ("CLI", test_cli_help)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"✗ {test_name} test crashed: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "="*60)
    print("Test Summary")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n✓ All tests passed! The toolkit is ready to use.")
        print("\nNext steps:")
        print("1. For Google Docs conversion, set up credentials.json")
        print("   See: docs/GOOGLE_DRIVE_SETUP.md")
        print("2. Run: python main.py --help")
        print("3. Check examples/usage_examples.py for code examples")
    else:
        print("\n⚠ Some tests failed. Please check the errors above.")
        print("Make sure all dependencies are installed:")
        print("  pip install -r requirements.txt")
    
    print("="*60)
    
    return passed == total


if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
