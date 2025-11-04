"""
Pytest configuration file with fixtures and hooks.
"""
import pytest
import logging
import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@pytest.fixture(scope="session")
def base_url():
    """Fixture to provide base URL for the application."""
    return "http://automationpractice.pl/index.php"


@pytest.fixture(scope="function")
def driver(request):
    """
    Fixture to create and manage WebDriver instance.
    Supports both headless and UI mode based on command line option.
    """
    # Get command line option for headless mode
    headless = request.config.getoption("--headless", default=False)
    
    # Setup Chrome options
    chrome_options = Options()
    if headless:
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--disable-gpu")
        logger.info("Running tests in headless mode")
    
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--disable-popup-blocking")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    # Create WebDriver instance
    try:
        # Use webdriver-manager to automatically download and manage chromedriver
        import os
        import shutil
        
        def find_chromedriver_executable(path):
            """Find the actual chromedriver.exe file."""
            # If path is already .exe, return it
            if path.endswith('.exe') and os.path.exists(path):
                return path
            
            # If path is a directory, look for chromedriver.exe inside
            if os.path.isdir(path):
                for root, dirs, files in os.walk(path):
                    for file in files:
                        if file == 'chromedriver.exe':
                            return os.path.join(root, file)
            
            # If path is a file but not .exe, look in parent directory
            parent_dir = os.path.dirname(path) if os.path.isfile(path) else path
            if os.path.exists(parent_dir):
                for file in os.listdir(parent_dir):
                    if file == 'chromedriver.exe':
                        return os.path.join(parent_dir, file)
            
            return None
        
        chromedriver_path = ChromeDriverManager().install()
        
        # Find the actual executable
        actual_path = find_chromedriver_executable(chromedriver_path)
        
        if not actual_path or not os.path.exists(actual_path):
            # Clear cache and retry
            logger.warning("ChromeDriver executable not found, clearing cache...")
            cache_path = os.path.join(os.path.expanduser("~"), ".wdm")
            if os.path.exists(cache_path):
                try:
                    shutil.rmtree(cache_path)
                    logger.info("Cache cleared, reinstalling ChromeDriver...")
                except Exception as e:
                    logger.warning(f"Could not clear cache: {e}")
            
            chromedriver_path = ChromeDriverManager().install()
            actual_path = find_chromedriver_executable(chromedriver_path)
        
        if not actual_path or not os.path.exists(actual_path):
            raise Exception(f"ChromeDriver executable not found. Searched: {chromedriver_path}")
        
        logger.info(f"Using ChromeDriver at: {actual_path}")
        service = Service(actual_path)
        driver = webdriver.Chrome(service=service, options=chrome_options)
        logger.info("Chrome WebDriver initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize WebDriver: {e}")
        raise
    
    # Set implicit wait
    driver.implicitly_wait(10)
    
    yield driver
    
    # Teardown: Close browser
    try:
        driver.quit()
        logger.info("WebDriver closed successfully")
    except Exception as e:
        logger.error(f"Error closing WebDriver: {e}")


@pytest.fixture(scope="function")
def setup_driver(driver, base_url):
    """
    Fixture to setup driver and navigate to base URL.
    """
    try:
        driver.get(base_url)
        logger.info(f"Navigated to base URL: {base_url}")
        # Wait a bit for page to load
        import time
        time.sleep(2)
        yield driver
    except Exception as e:
        logger.error(f"Error in setup_driver: {e}")
        raise


def pytest_addoption(parser):
    """Add custom command line options."""
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run tests in headless mode"
    )
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to use for tests (chrome, firefox)"
    )


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to capture screenshot on test failure.
    Screenshots are saved in reports/screenshots directory.
    """
    outcome = yield
    report = outcome.get_result()
    
    # Create screenshots directory if it doesn't exist
    screenshots_dir = os.path.join("reports", "screenshots")
    os.makedirs(screenshots_dir, exist_ok=True)
    
    # Take screenshot on failure (both setup and test failures)
    if report.failed:
        # Try to get driver from various possible fixture names
        driver = None
        for fixture_name in ["driver", "setup_driver"]:
            if fixture_name in item.funcargs:
                try:
                    driver = item.funcargs[fixture_name]
                    break
                except:
                    pass
        
        # Also try to get from test instance if it exists
        if driver is None and hasattr(item, "instance"):
            try:
                if hasattr(item.instance, "driver"):
                    driver = item.instance.driver
            except:
                pass
        
        if driver:
            try:
                # Generate screenshot filename
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                test_name = item.name.replace("::", "_").replace("/", "_")
                screenshot_path = os.path.join(
                    screenshots_dir,
                    f"{test_name}_{timestamp}.png"
                )
                
                # Take screenshot
                driver.save_screenshot(screenshot_path)
                logger.info(f"Screenshot saved: {screenshot_path}")
                
                # Attach screenshot to HTML report
                if hasattr(report, "extra"):
                    from pytest_html import extras
                    report.extra = extras.png(screenshot_path)
            except Exception as e:
                logger.error(f"Failed to take screenshot: {e}")


@pytest.fixture(scope="session", autouse=True)
def create_reports_directory():
    """Fixture to create reports directory before test session."""
    os.makedirs("reports", exist_ok=True)
    os.makedirs(os.path.join("reports", "screenshots"), exist_ok=True)
    logger.info("Reports directory created")

