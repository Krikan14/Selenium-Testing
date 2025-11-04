# Selenium Automated Testing Framework

A complete automated test suite for web application testing using Selenium WebDriver and PyTest, following the Page Object Model (POM) design pattern.

## 🎯 Overview

This framework provides:
- Automated testing for e-commerce web applications
- Data-driven testing with CSV and JSON support
- HTML test reports with screenshots on failure
- CI/CD ready (GitHub Actions support)
- Page Object Model for maintainability

## 📁 Project Structure

```
selenium_automation_project/
│
├── drivers/                    # WebDriver executables (optional)
│   └── chromedriver.exe
│
├── pages/                      # Page Object Model classes
│   ├── base_page.py           # Base page with common utilities
│   ├── login_page.py          # Login page object
│   ├── search_page.py         # Search page object
│   └── cart_page.py           # Cart page object
│
├── tests/                      # Test cases
│   ├── test_login.py          # Login test cases
│   ├── test_search.py         # Search test cases
│   └── test_cart.py           # Cart test cases
│
├── data/                       # Test data files
│   ├── credentials.csv        # Login credentials
│   └── test_data.json         # Test data in JSON format
│
├── reports/                    # Test reports and screenshots
│   ├── report.html            # HTML test report (generated)
│   └── screenshots/           # Screenshots of failed tests
│
├── conftest.py                 # Pytest configuration and fixtures
├── pytest.ini                  # Pytest settings
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.8 or higher
- Chrome browser installed
- pip (Python package installer)

### Installation Steps

1. **Clone or download this project**

2. **Navigate to the project directory**
   ```bash
   cd selenium_automation_project
   ```

3. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```

4. **Activate virtual environment**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

5. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

6. **Verify installation**
   ```bash
   pytest --version
   ```

## 🧪 Running Tests

### Run All Tests

```bash
pytest
```

This will:
- Run all test cases
- Generate HTML report in `reports/report.html`
- Save screenshots of failed tests in `reports/screenshots/`

### Run Specific Test Files

```bash
# Run only login tests
pytest tests/test_login.py

# Run only search tests
pytest tests/test_search.py

# Run only cart tests
pytest tests/test_cart.py
```

### Run Tests by Markers

```bash
# Run login tests
pytest -m login

# Run search tests
pytest -m search

# Run cart tests
pytest -m cart
```

### Run Tests in Headless Mode

```bash
pytest --headless
```

### Run with Verbose Output

```bash
pytest -v
```

### Run with Custom HTML Report Location

```bash
pytest --html=reports/custom_report.html --self-contained-html
```

## 📊 Test Reports

After running tests, you can view the HTML report:

1. Navigate to `reports/` directory
2. Open `report.html` in your web browser

The report includes:
- Test execution summary
- Pass/fail status for each test
- Execution time
- Screenshots of failed tests (automatically attached)

## 🗂️ Test Data

### CSV Format (credentials.csv)

```csv
email,password,expected_result
test@example.com,test123,success
invalid@example.com,wrongpassword,fail
```

### JSON Format (test_data.json)

```json
{
  "login_test_data": [
    {
      "email": "test@example.com",
      "password": "test123",
      "expected_result": "success"
    }
  ],
  "search_test_data": [
    {
      "search_term": "dress",
      "expected_results": true
    }
  ]
}
```

## 🔧 Configuration

### Pytest Configuration (pytest.ini)

The framework is pre-configured with:
- Test discovery paths
- HTML report generation
- Verbose output
- Custom markers (login, search, cart)

### Browser Configuration

By default, the framework uses Chrome browser. The WebDriver is automatically managed using `webdriver-manager`, so you don't need to manually download ChromeDriver.

To change browser settings, modify `conftest.py`:

```python
# In conftest.py, modify the driver fixture
chrome_options.add_argument("--headless")  # For headless mode
```

## 📸 Screenshots

Screenshots are automatically captured when tests fail and saved in:
- `reports/screenshots/`

The screenshot filename format: `{test_name}_{timestamp}.png`

## 🔄 Continuous Integration

### GitHub Actions

The project includes a GitHub Actions workflow (`.github/workflows/ci.yml`) that:
- Runs tests on every push
- Generates HTML reports
- Supports multiple Python versions

To use it:
1. Push code to GitHub
2. Workflow runs automatically
3. Check Actions tab for results

### Jenkins

To run in Jenkins:

1. Create a new Jenkins job
2. Configure build steps:
   ```bash
   pip install -r requirements.txt
   pytest --html=reports/report.html --self-contained-html
   ```
3. Archive HTML reports: `reports/**/*.html`

## 🧩 Page Object Model

The framework follows the Page Object Model pattern:

- **BasePage**: Contains common WebDriver utilities
- **LoginPage**: Handles login functionality
- **SearchPage**: Handles search functionality
- **CartPage**: Handles cart and checkout functionality

Each page class inherits from `BasePage` and provides:
- Element locators
- Page-specific methods
- Logging

## 📝 Example Test Execution

```bash
$ pytest tests/test_login.py -v

============================= test session starts =============================
platform win32 -- Python 3.10.0
pytest-7.4.3
=============================
tests/test_login.py::TestLogin::test_login_valid_credentials PASSED
tests/test_login.py::TestLogin::test_login_invalid_credentials PASSED
============================= 2 passed in 15.23s ==============================
```

## 🐛 Troubleshooting

### ChromeDriver Issues

If you encounter ChromeDriver issues:
- The framework uses `webdriver-manager` to automatically download the correct ChromeDriver version
- Ensure Chrome browser is installed and up to date

### Import Errors

If you see import errors:
- Ensure virtual environment is activated
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Check Python path includes the project directory

### Test Failures

If tests fail:
- Check screenshots in `reports/screenshots/`
- Review HTML report for detailed error messages
- Verify the website URL is accessible
- Check test data in `data/` directory

## 📚 Additional Features

### Logging

The framework includes comprehensive logging:
- Test execution logs
- Element interaction logs
- Error logs

Logs are displayed in the console during test execution.

### Parallel Execution (Optional)

To run tests in parallel:

```bash
pip install pytest-xdist
pytest -n auto
```

### Retry Failed Tests (Optional)

To retry failed tests:

```bash
pip install pytest-rerunfailures
pytest --reruns 2 --reruns-delay 1
```

## 🎓 Best Practices

1. **Data-Driven Testing**: Use CSV/JSON files for test data
2. **Page Object Model**: Keep page logic separate from test logic
3. **Fixtures**: Use pytest fixtures for setup/teardown
4. **Screenshots**: Automatically captured on failure
5. **Reports**: Always review HTML reports after test runs

## 📄 License

This project is provided as-is for educational and testing purposes.

## 🤝 Contributing

Feel free to extend this framework with:
- Additional test cases
- Support for more browsers (Firefox, Edge)
- Custom reporting
- API testing integration

## 📧 Support

For issues or questions:
1. Check the HTML report for detailed error messages
2. Review screenshots in `reports/screenshots/`
3. Check test logs in console output

---

**Happy Testing! 🚀**

