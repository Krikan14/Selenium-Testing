"""
Search Page Object Model for automationpractice.pl
"""
import logging
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SearchPage(BasePage):
    """Page Object for the search functionality."""
    
    # Locators
    SEARCH_INPUT = (By.ID, "search_query_top")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[name='submit_search']")
    SEARCH_RESULTS = (By.CSS_SELECTOR, "ul.product_list li, div.product-container, article.product-miniature")
    NO_RESULTS_MESSAGE = (By.CSS_SELECTOR, "p.alert.alert-warning")
    PRODUCT_NAME = (By.CSS_SELECTOR, "h5.product-name a, h3.product-title a, a.product-name, .product-name a, .product-title a")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "span.price")
    
    def __init__(self, driver):
        """Initialize SearchPage with WebDriver instance."""
        super().__init__(driver)
        self.logger = logging.getLogger(__name__)
    
    def enter_search_term(self, search_term):
        """
        Enter search term in the search box.
        
        Args:
            search_term: Term to search for
        """
        self.send_keys(self.SEARCH_INPUT, search_term)
        self.logger.info(f"Entered search term: {search_term}")
    
    def click_search_button(self):
        """Click on the search button."""
        self.click(self.SEARCH_BUTTON)
        self.logger.info("Clicked on search button")
    
    def search(self, search_term):
        """
        Perform a search operation.
        
        Args:
            search_term: Term to search for
            
        Returns:
            SearchPage instance
        """
        try:
            self.enter_search_term(search_term)
            self.click_search_button()
            import time
            time.sleep(2)  # Wait for search results to load
            return self
        except Exception as e:
            self.logger.error(f"Error during search: {e}")
            raise
    
    def get_search_results_count(self):
        """
        Get the number of search results.
        
        Returns:
            Number of search results
        """
        results = self.find_elements(self.SEARCH_RESULTS)
        count = len(results)
        self.logger.info(f"Found {count} search results")
        return count
    
    def get_no_results_message(self):
        """
        Get the 'no results' message if search returns no results.
        
        Returns:
            No results message or None
        """
        try:
            if self.is_element_present(self.NO_RESULTS_MESSAGE):
                return self.get_text(self.NO_RESULTS_MESSAGE)
        except Exception as e:
            self.logger.error(f"Error getting no results message: {e}")
        return None
    
    def click_first_product(self):
        """Click on the first product in search results."""
        try:
            import time
            time.sleep(1)  # Wait for results to stabilize
            
            # Try multiple locator strategies
            locators = [
                (By.CSS_SELECTOR, "h5.product-name a"),
                (By.CSS_SELECTOR, "h3.product-title a"),
                (By.CSS_SELECTOR, "a.product-name"),
                (By.CSS_SELECTOR, ".product-name a"),
                (By.CSS_SELECTOR, "ul.product_list li h5 a"),
            ]
            
            clicked = False
            for locator in locators:
                try:
                    products = self.find_elements(locator, timeout=3)
                    if products:
                        products[0].click()
                        self.logger.info(f"Clicked on first product using locator: {locator}")
                        clicked = True
                        time.sleep(2)  # Wait for product page to load
                        break
                except:
                    continue
            
            if not clicked:
                raise Exception("No products found in search results with any locator")
        except Exception as e:
            self.logger.error(f"Error clicking first product: {e}")
            raise
    
    def get_product_names(self):
        """
        Get names of all products in search results.
        
        Returns:
            List of product names
        """
        product_names = []
        try:
            import time
            time.sleep(1)  # Wait for results to render
            
            # Try multiple locator strategies
            locators = [
                (By.CSS_SELECTOR, "h5.product-name a"),
                (By.CSS_SELECTOR, "h3.product-title a"),
                (By.CSS_SELECTOR, "a.product-name"),
                (By.CSS_SELECTOR, ".product-name a"),
                (By.CSS_SELECTOR, ".product-title a"),
                (By.CSS_SELECTOR, "ul.product_list li h5 a"),
                (By.CSS_SELECTOR, "ul.product_list li a.product-name"),
            ]
            
            products = []
            for locator in locators:
                try:
                    found = self.find_elements(locator, timeout=3)
                    if found:
                        products = found
                        self.logger.info(f"Found products using locator: {locator}")
                        break
                except:
                    continue
            
            for product in products:
                try:
                    name = product.text.strip()
                    if name:
                        product_names.append(name)
                except:
                    pass
            
            self.logger.info(f"Retrieved {len(product_names)} product names")
        except Exception as e:
            self.logger.error(f"Error getting product names: {e}")
        return product_names

