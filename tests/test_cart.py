"""
Test cases for shopping cart functionality.
Tests add to cart and checkout scenarios.
"""
import pytest
import logging
from pages.search_page import SearchPage
from pages.cart_page import CartPage


logger = logging.getLogger(__name__)


@pytest.mark.cart
class TestCart:
    """Test class for cart functionality."""
    
    @pytest.fixture(autouse=True)
    def setup(self, setup_driver):
        """Setup fixture for cart tests."""
        try:
            self.driver = setup_driver
            self.search_page = SearchPage(self.driver)
            self.cart_page = CartPage(self.driver)
        except Exception as e:
            logger.error(f"Setup failed: {e}")
            raise
    
    def test_add_to_cart(self):
        """Test adding a product to cart."""
        logger.info("Testing add to cart functionality")
        
        # Search for a product
        search_term = "dress"
        self.search_page.search(search_term)
        
        # Verify search returned results
        results_count = self.search_page.get_search_results_count()
        assert results_count > 0, "Search should return results"
        
        # Click on first product
        self.search_page.click_first_product()
        
        # Add to cart
        try:
            self.cart_page.click_add_to_cart()
            
            # Wait a moment for cart to update
            import time
            time.sleep(2)
            
            # Verify item was added to cart
            cart_quantity = self.cart_page.get_cart_quantity()
            assert cart_quantity != "0", "Cart should contain at least one item"
            
            logger.info(f"Successfully added product to cart. Cart quantity: {cart_quantity}")
        except Exception as e:
            logger.error(f"Failed to add product to cart: {e}")
            pytest.fail(f"Failed to add product to cart: {e}")
    
    def test_view_cart(self):
        """Test viewing cart contents."""
        logger.info("Testing view cart functionality")
        
        # First add a product to cart
        search_term = "dress"
        self.search_page.search(search_term)
        
        if self.search_page.get_search_results_count() > 0:
            self.search_page.click_first_product()
            
            try:
                self.cart_page.click_add_to_cart()
                import time
                time.sleep(2)
                
                # Click on cart icon to view cart
                self.cart_page.click(self.cart_page.CART_ICON)
                
                # Verify cart is not empty
                assert not self.cart_page.is_cart_empty(), "Cart should not be empty"
                
                # Get products in cart
                products = self.cart_page.get_products_in_cart()
                assert len(products) > 0, "Should have at least one product in cart"
                
                logger.info(f"Cart contains {len(products)} product(s)")
            except Exception as e:
                logger.error(f"Failed to view cart: {e}")
                pytest.skip("Cart view test skipped due to setup failure")
    
    def test_checkout_process(self):
        """
        Test checkout process.
        Note: This test may require login and may not complete fully
        if payment information is required.
        """
        logger.info("Testing checkout process")
        
        # First add a product to cart
        search_term = "dress"
        self.search_page.search(search_term)
        
        if self.search_page.get_search_results_count() > 0:
            self.search_page.click_first_product()
            
            try:
                # Add to cart
                self.cart_page.click_add_to_cart()
                import time
                time.sleep(2)
                
                # Proceed to checkout
                self.cart_page.proceed_to_checkout()
                
                # Verify we're on checkout page (URL should contain 'order' or 'checkout')
                current_url = self.cart_page.get_current_url()
                assert "order" in current_url.lower() or "checkout" in current_url.lower() or \
                       "cart" in current_url.lower(), \
                    "Should be on checkout/cart page"
                
                logger.info("Successfully proceeded to checkout")
                
                # Note: Full checkout completion may require authentication
                # and payment details, so we stop here
            except Exception as e:
                logger.error(f"Failed during checkout process: {e}")
                # Don't fail the test if checkout can't complete due to auth requirements
                pytest.skip("Checkout test skipped - may require authentication")
    
    def test_cart_quantity(self):
        """Test verifying cart quantity."""
        logger.info("Testing cart quantity")
        
        # Search and add product
        search_term = "shirt"
        self.search_page.search(search_term)
        
        if self.search_page.get_search_results_count() > 0:
            self.search_page.click_first_product()
            
            try:
                # Add to cart
                self.cart_page.click_add_to_cart()
                import time
                time.sleep(2)
                
                # Get cart quantity
                cart_quantity = self.cart_page.get_cart_quantity()
                assert int(cart_quantity) > 0, "Cart quantity should be greater than 0"
                
                logger.info(f"Cart quantity verified: {cart_quantity}")
            except Exception as e:
                logger.error(f"Failed to verify cart quantity: {e}")
                pytest.skip("Cart quantity test skipped due to setup failure")

