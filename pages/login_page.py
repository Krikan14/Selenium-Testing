"""
Login Page Object Model for automationpractice.pl
"""
import logging
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page Object for the login page."""
    
    # Locators
    SIGN_IN_LINK = (By.CSS_SELECTOR, "a.login")
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "passwd")
    SIGN_IN_BUTTON = (By.ID, "SubmitLogin")
    SIGN_OUT_LINK = (By.CSS_SELECTOR, "a.logout")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "div.alert.alert-danger")
    ACCOUNT_INFO = (By.CSS_SELECTOR, "div.header_user_info")
    
    def __init__(self, driver):
        """Initialize LoginPage with WebDriver instance."""
        super().__init__(driver)
        self.logger = logging.getLogger(__name__)
    
    def click_sign_in_link(self):
        """Click on the Sign In link."""
        try:
            self.click(self.SIGN_IN_LINK)
            self.logger.info("Clicked on Sign In link")
            import time
            time.sleep(1)  # Wait for login page to load
        except Exception as e:
            self.logger.error(f"Error clicking sign in link: {e}")
            raise
    
    def enter_email(self, email):
        """
        Enter email address in the email field.
        
        Args:
            email: Email address to enter
        """
        self.send_keys(self.EMAIL_INPUT, email)
    
    def enter_password(self, password):
        """
        Enter password in the password field.
        
        Args:
            password: Password to enter
        """
        self.send_keys(self.PASSWORD_INPUT, password)
    
    def click_sign_in_button(self):
        """Click on the Sign In button."""
        self.click(self.SIGN_IN_BUTTON)
        self.logger.info("Clicked on Sign In button")
    
    def login(self, email, password):
        """
        Complete login flow.
        
        Args:
            email: Email address
            password: Password
            
        Returns:
            LoginPage instance
        """
        try:
            self.click_sign_in_link()
            import time
            time.sleep(1)  # Wait for login form to appear
            self.enter_email(email)
            self.enter_password(password)
            self.click_sign_in_button()
            time.sleep(2)  # Wait for login to process
            return self
        except Exception as e:
            self.logger.error(f"Error during login: {e}")
            raise
    
    def is_logged_in(self):
        """
        Check if user is logged in.
        
        Returns:
            True if logged in, False otherwise
        """
        try:
            # Check for logout link or account info
            return (self.is_element_present(self.SIGN_OUT_LINK) or 
                   self.is_element_present(self.ACCOUNT_INFO))
        except Exception as e:
            self.logger.error(f"Error checking login status: {e}")
            return False
    
    def get_error_message(self):
        """
        Get error message if login fails.
        
        Returns:
            Error message text or None
        """
        try:
            return self.get_text(self.ERROR_MESSAGE)
        except Exception as e:
            self.logger.error(f"Error getting error message: {e}")
            return None
    
    def logout(self):
        """Logout from the application."""
        if self.is_logged_in():
            self.click(self.SIGN_OUT_LINK)
            self.logger.info("Logged out successfully")

