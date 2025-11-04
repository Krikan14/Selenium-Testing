# 🚀 Quick Start Guide

## Step 1: Install Python Packages

Open PowerShell or Command Prompt in this directory and run:

```bash
pip install -r requirements.txt
```

**Note:** Make sure you have Python 3.8+ installed. Check with: `python --version`

## Step 2: Run Tests

### Option A: Using the Batch Script (Easiest for Windows)
```bash
run_tests.bat
```

### Option B: Using pytest directly

**Run ALL tests:**
```bash
pytest
```

**Run specific test file:**
```bash
pytest tests/test_search.py
pytest tests/test_login.py
pytest tests/test_cart.py
```

**Run with verbose output:**
```bash
pytest -v
```

**Run in headless mode (no browser window):**
```bash
pytest --headless
```

**Run specific test by marker:**
```bash
pytest -m login
pytest -m search
pytest -m cart
```

## Step 3: View Results

After tests complete:
1. Open `reports/report.html` in your web browser
2. Check `reports/screenshots/` for any failed test screenshots

## Troubleshooting

### If you get "pytest: command not found"
```bash
python -m pytest
```

### If ChromeDriver errors occur
The framework automatically downloads ChromeDriver. Just make sure:
- Chrome browser is installed
- You have internet connection

### If import errors occur
Make sure you're in the project directory:
```bash
cd C:\Users\krish\Videos\Anime!\code\Selenium-Testing
```

## Example Output

```
============================= test session starts =============================
platform win32 -- Python 3.10.0
pytest-7.4.3
collected 8 items

tests/test_login.py::TestLogin::test_login_invalid_credentials PASSED
tests/test_search.py::TestSearch::test_search_dress PASSED
tests/test_cart.py::TestCart::test_add_to_cart PASSED

============================= 8 passed in 45.23s =============================
```

## Next Steps

- Customize test data in `data/credentials.csv` and `data/test_data.json`
- Add more test cases in the `tests/` directory
- Review the HTML report for detailed results

