"""
Cart Page Object Model for automationpractice.pl
"""
import logging
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    """Page Object for the shopping cart functionality."""
    
    # Locators
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button[name='Submit'], button[name='Submit'] span, p#add_to_cart button")
    PROCEED_TO_CHECKOUT_BUTTON = (By.CSS_SELECTOR, "a[title='Proceed to checkout'], a.button-medium[title='Proceed to checkout']")
    CART_QUANTITY = (By.CSS_SELECTOR, "span.ajax_cart_quantity")
    CART_ICON = (By.CSS_SELECTOR, "a[title='View my shopping cart']")
    CART_PRODUCTS = (By.CSS_SELECTOR, "table#cart_summary tbody tr")
    PRODUCT_NAME_IN_CART = (By.CSS_SELECTOR, "td.cart_description p.product-name a")
    PRODUCT_QUANTITY = (By.CSS_SELECTOR, "input.cart_quantity_input")
    DELETE_BUTTON = (By.CSS_SELECTOR, "a.cart_quantity_delete")
    EMPTY_CART_MESSAGE = (By.CSS_SELECTOR, "p.alert.alert-warning")
    CHECKOUT_STEP_BUTTON = (By.CSS_SELECTOR, "button[name='processAddress']")
    TERMS_CHECKBOX = (By.ID, "cgv")
    PAYMENT_BY_BANK = (By.CSS_SELECTOR, "a.bankwire")
    CONFIRM_ORDER_BUTTON = (By.CSS_SELECTOR, "button.button-medium")
    ORDER_CONFIRMATION = (By.CSS_SELECTOR, "p.cheque-indent strong")
    
    def __init__(self, driver):
        """Initialize CartPage with WebDriver instance."""
        super().__init__(driver)
        self.logger = logging.getLogger(__name__)
    
    def click_add_to_cart(self):
        """Click on Add to Cart button."""
        try:
            import time
            time.sleep(1)  # Wait for page to fully load
            # Try multiple locator strategies
            locators = [
                (By.CSS_SELECTOR, "button[name='Submit']"),
                (By.CSS_SELECTOR, "p#add_to_cart button"),
                (By.ID, "add_to_cart"),
                (By.CSS_SELECTOR, "button.exclusive")
            ]
            
            clicked = False
            for locator in locators:
                try:
                    if self.is_element_present(locator, timeout=3):
                        self.click(locator)
                        self.logger.info(f"Clicked on Add to Cart button using: {locator}")
                        clicked = True
                        time.sleep(2)  # Wait for cart popup/update
                        break
                except:
                    continue
            
            if not clicked:
                raise Exception("Add to Cart button not found with any locator")
        except Exception as e:
            self.logger.error(f"Error clicking Add to Cart: {e}")
            raise
    
    def proceed_to_checkout(self):
        """Click on Proceed to Checkout button."""
        try:
            self.click(self.PROCEED_TO_CHECKOUT_BUTTON)
            self.logger.info("Clicked on Proceed to Checkout")
        except Exception as e:
            self.logger.error(f"Error proceeding to checkout: {e}")
            raise
    
    def get_cart_quantity(self):
        """
        Get the number of items in cart.
        
        Returns:
            Cart quantity as string
        """
        try:
            if self.is_element_present(self.CART_QUANTITY):
                return self.get_text(self.CART_QUANTITY)
        except Exception as e:
            self.logger.error(f"Error getting cart quantity: {e}")
        return "0"
    
    def is_cart_empty(self):
        """
        Check if cart is empty.
        
        Returns:
            True if cart is empty, False otherwise
        """
        return self.is_element_present(self.EMPTY_CART_MESSAGE)
    
    def get_products_in_cart(self):
        """
        Get list of products in the cart.
        
        Returns:
            List of product names in cart
        """
        products = []
        try:
            product_elements = self.find_elements(self.PRODUCT_NAME_IN_CART)
            for product in product_elements:
                products.append(product.text)
            self.logger.info(f"Found {len(products)} products in cart")
        except Exception as e:
            self.logger.error(f"Error getting products in cart: {e}")
        return products
    
    def delete_product_from_cart(self, index=0):
        """
        Delete a product from cart.
        
        Args:
            index: Index of product to delete (default: 0)
        """
        try:
            delete_buttons = self.find_elements(self.DELETE_BUTTON)
            if delete_buttons and index < len(delete_buttons):
                delete_buttons[index].click()
                self.logger.info(f"Deleted product at index {index}")
        except Exception as e:
            self.logger.error(f"Error deleting product: {e}")
    
    def proceed_through_checkout(self):
        """Proceed through the checkout steps."""
        try:
            # Step 1: Proceed from cart
            if self.is_element_present(self.PROCEED_TO_CHECKOUT_BUTTON):
                self.proceed_to_checkout()
            
            # Step 2: Proceed from address step
            if self.is_element_present(self.CHECKOUT_STEP_BUTTON):
                self.click(self.CHECKOUT_STEP_BUTTON)
                self.logger.info("Proceeded through address step")
            
            # Step 3: Accept terms and proceed
            if self.is_element_present(self.TERMS_CHECKBOX):
                self.click(self.TERMS_CHECKBOX)
                self.logger.info("Accepted terms and conditions")
                if self.is_element_present(self.CHECKOUT_STEP_BUTTON):
                    self.click(self.CHECKOUT_STEP_BUTTON)
            
            # Step 4: Choose payment method
            if self.is_element_present(self.PAYMENT_BY_BANK):
                self.click(self.PAYMENT_BY_BANK)
                self.logger.info("Selected bank wire payment")
            
            # Step 5: Confirm order
            if self.is_element_present(self.CONFIRM_ORDER_BUTTON):
                self.click(self.CONFIRM_ORDER_BUTTON)
                self.logger.info("Confirmed order")
        except Exception as e:
            self.logger.error(f"Error during checkout process: {e}")
            raise
    
    def is_order_confirmed(self):
        """
        Check if order is confirmed.
        
        Returns:
            True if order confirmation message is present
        """
        return self.is_element_present(self.ORDER_CONFIRMATION)
    
    def get_order_confirmation_message(self):
        """
        Get order confirmation message.
        
        Returns:
            Order confirmation message or None
        """
        try:
            if self.is_order_confirmed():
                return self.get_text(self.ORDER_CONFIRMATION)
        except Exception as e:
            self.logger.error(f"Error getting order confirmation: {e}")
        return None

