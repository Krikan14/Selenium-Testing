"""
Base Page Object Model class containing common WebDriver utilities.
All page classes should inherit from this base class.
"""
import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException


class BasePage:
    """Base page class with common methods for all page objects."""
    
    def __init__(self, driver):
        """
        Initialize the base page with WebDriver instance.
        
        Args:
            driver: WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.logger = logging.getLogger(__name__)
    
    def find_element(self, locator, timeout=10):
        """
        Find a single element on the page.
        
        Args:
            locator: Tuple (By, value) or string CSS selector
            timeout: Maximum time to wait for element
            
        Returns:
            WebElement if found
        """
        try:
            if isinstance(locator, str):
                locator = (By.CSS_SELECTOR, locator)
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return element
        except TimeoutException as e:
            self.logger.error(f"Element not found within {timeout}s: {locator}")
            # Log current URL for debugging
            try:
                self.logger.error(f"Current URL: {self.driver.current_url}")
            except:
                pass
            raise
        except Exception as e:
            self.logger.error(f"Error finding element {locator}: {e}")
            raise
    
    def find_elements(self, locator, timeout=10):
        """
        Find multiple elements on the page.
        
        Args:
            locator: Tuple (By, value) or string CSS selector
            timeout: Maximum time to wait for elements
            
        Returns:
            List of WebElements
        """
        try:
            if isinstance(locator, str):
                locator = (By.CSS_SELECTOR, locator)
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return self.driver.find_elements(*locator)
        except TimeoutException:
            self.logger.error(f"Elements not found: {locator}")
            return []
    
    def click(self, locator, timeout=10):
        """
        Click on an element after waiting for it to be clickable.
        
        Args:
            locator: Tuple (By, value) or string CSS selector
            timeout: Maximum time to wait for element
        """
        try:
            if isinstance(locator, str):
                locator = (By.CSS_SELECTOR, locator)
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
            self.logger.info(f"Clicked on element: {locator}")
        except TimeoutException:
            self.logger.error(f"Element not clickable: {locator}")
            raise
    
    def send_keys(self, locator, text, timeout=10):
        """
        Send text to an input field.
        
        Args:
            locator: Tuple (By, value) or string CSS selector
            text: Text to send
            timeout: Maximum time to wait for element
        """
        try:
            if isinstance(locator, str):
                locator = (By.CSS_SELECTOR, locator)
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            element.clear()
            element.send_keys(text)
            self.logger.info(f"Sent text '{text}' to element: {locator}")
        except TimeoutException:
            self.logger.error(f"Element not found for sending keys: {locator}")
            raise
    
    def get_text(self, locator, timeout=10):
        """
        Get text from an element.
        
        Args:
            locator: Tuple (By, value) or string CSS selector
            timeout: Maximum time to wait for element
            
        Returns:
            Text content of the element
        """
        try:
            if isinstance(locator, str):
                locator = (By.CSS_SELECTOR, locator)
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return element.text
        except TimeoutException:
            self.logger.error(f"Element not found for getting text: {locator}")
            raise
    
    def is_element_present(self, locator, timeout=5):
        """
        Check if an element is present on the page.
        
        Args:
            locator: Tuple (By, value) or string CSS selector
            timeout: Maximum time to wait for element
            
        Returns:
            True if element is present, False otherwise
        """
        try:
            if isinstance(locator, str):
                locator = (By.CSS_SELECTOR, locator)
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False
    
    def wait_for_url(self, url_pattern, timeout=10):
        """
        Wait for URL to match a pattern.
        
        Args:
            url_pattern: Expected URL pattern
            timeout: Maximum time to wait
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.url_contains(url_pattern)
            )
        except TimeoutException:
            self.logger.error(f"URL did not match pattern: {url_pattern}")
            raise
    
    def get_current_url(self):
        """Get the current page URL."""
        return self.driver.current_url
    
    def navigate_to(self, url):
        """
        Navigate to a specific URL.
        
        Args:
            url: URL to navigate to
        """
        self.driver.get(url)
        self.logger.info(f"Navigated to: {url}")

