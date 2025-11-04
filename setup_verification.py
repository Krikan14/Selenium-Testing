"""
Quick setup verification script.
Run this to verify your environment is set up correctly.
"""
import sys
import os

def check_python_version():
    """Check if Python version is 3.8 or higher."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python 3.8+ required. Current version: {version.major}.{version.minor}")
        return False
    print(f"✅ Python version: {version.major}.{version.minor}.{version.micro}")
    return True

def check_dependencies():
    """Check if required packages are installed."""
    required_packages = [
        'selenium',
        'pytest',
        'pytest_html',
        'webdriver_manager'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✅ {package} is installed")
        except ImportError:
            print(f"❌ {package} is NOT installed")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("   Run: pip install -r requirements.txt")
        return False
    return True

def check_directories():
    """Check if required directories exist."""
    required_dirs = [
        'pages',
        'tests',
        'data',
        'reports',
        'reports/screenshots'
    ]
    
    all_exist = True
    for dir_path in required_dirs:
        if os.path.exists(dir_path):
            print(f"✅ Directory exists: {dir_path}")
        else:
            print(f"❌ Directory missing: {dir_path}")
            all_exist = False
            # Create missing directory
            os.makedirs(dir_path, exist_ok=True)
            print(f"   Created: {dir_path}")
    
    return all_exist

def check_data_files():
    """Check if test data files exist."""
    data_files = [
        'data/credentials.csv',
        'data/test_data.json'
    ]
    
    all_exist = True
    for file_path in data_files:
        if os.path.exists(file_path):
            print(f"✅ Data file exists: {file_path}")
        else:
            print(f"❌ Data file missing: {file_path}")
            all_exist = False
    
    return all_exist

def main():
    """Run all verification checks."""
    print("=" * 50)
    print("Selenium Automation Framework - Setup Verification")
    print("=" * 50)
    print()
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Directories", check_directories),
        ("Data Files", check_data_files)
    ]
    
    results = []
    for name, check_func in checks:
        print(f"\n📋 Checking {name}...")
        results.append(check_func())
    
    print("\n" + "=" * 50)
    if all(results):
        print("✅ All checks passed! You're ready to run tests.")
        print("\nNext steps:")
        print("  1. Run tests: pytest")
        print("  2. Run with headless: pytest --headless")
        print("  3. Run specific test: pytest tests/test_login.py")
    else:
        print("❌ Some checks failed. Please fix the issues above.")
    print("=" * 50)

if __name__ == "__main__":
    main()

