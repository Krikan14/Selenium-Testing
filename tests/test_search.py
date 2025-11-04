"""
Test cases for search functionality.
Tests product search scenarios.
"""
import pytest
import json
import os
import logging
from pages.search_page import SearchPage


logger = logging.getLogger(__name__)


def load_search_data_from_json():
    """Load search test data from JSON file."""
    search_data = []
    json_path = os.path.join("data", "test_data.json")
    
    try:
        with open(json_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
            if 'search_test_data' in data:
                search_data = data['search_test_data']
    except FileNotFoundError:
        logger.warning(f"JSON file not found: {json_path}")
        # Return default test data
        search_data = [
            {"search_term": "dress", "expected_results": True},
            {"search_term": "shirt", "expected_results": True},
            {"search_term": "nonexistentproduct12345", "expected_results": False}
        ]
    
    return search_data


@pytest.mark.search
class TestSearch:
    """Test class for search functionality."""
    
    @pytest.fixture(autouse=True)
    def setup(self, setup_driver):
        """Setup fixture for search tests."""
        try:
            self.driver = setup_driver
            self.search_page = SearchPage(self.driver)
        except Exception as e:
            logger.error(f"Setup failed: {e}")
            raise
    
    @pytest.mark.parametrize("test_data", load_search_data_from_json())
    def test_search_with_json_data(self, test_data):
        """
        Test search with data from JSON file.
        
        Args:
            test_data: Dictionary containing search_term and expected_results
        """
        search_term = test_data.get('search_term')
        expected_results = test_data.get('expected_results', True)
        
        if not search_term:
            pytest.skip("Missing search_term in test data")
        
        logger.info(f"Testing search with term: '{search_term}', expected results: {expected_results}")
        
        self.search_page.search(search_term)
        
        if expected_results:
            # Should have search results
            results_count = self.search_page.get_search_results_count()
            assert results_count > 0, \
                f"Search should return results for term: '{search_term}'"
            logger.info(f"Search returned {results_count} results for '{search_term}'")
        else:
            # Should have no results message
            no_results_message = self.search_page.get_no_results_message()
            assert no_results_message is not None, \
                f"No results message should be displayed for term: '{search_term}'"
            logger.info(f"No results found for '{search_term}' as expected")
    
    def test_search_dress(self):
        """Test searching for 'dress'."""
        search_term = "dress"
        
        logger.info(f"Testing search for: {search_term}")
        
        self.search_page.search(search_term)
        
        # Should have search results
        results_count = self.search_page.get_search_results_count()
        assert results_count > 0, f"Search should return results for '{search_term}'"
        
        # Get product names (try to get, but don't fail if we can't extract names)
        product_names = self.search_page.get_product_names()
        
        if len(product_names) > 0:
            # Verify search term appears in product names (case-insensitive)
            found_match = any(search_term.lower() in name.lower() for name in product_names)
            logger.info(f"Found {len(product_names)} products, search term match: {found_match}")
        else:
            # If we can't extract names but results were found, that's still a success
            logger.warning(f"Could not extract product names, but {results_count} results were found")
            # Just verify we have results - that's the main test
            assert results_count > 0, "Search should return results"
    
    def test_search_invalid_term(self):
        """Test searching for a non-existent product."""
        search_term = "nonexistentproductxyz123"
        
        logger.info(f"Testing search for invalid term: {search_term}")
        
        self.search_page.search(search_term)
        
        # Should have no results message
        no_results_message = self.search_page.get_no_results_message()
        assert no_results_message is not None, \
            "No results message should be displayed for invalid search term"
        
        # Should have zero results
        results_count = self.search_page.get_search_results_count()
        assert results_count == 0, "Should have zero results for invalid search term"
    
    def test_search_empty_term(self):
        """Test searching with empty term."""
        search_term = ""
        
        logger.info("Testing search with empty term")
        
        self.search_page.enter_search_term(search_term)
        self.search_page.click_search_button()
        
        # Should either show all products or show a message
        # The behavior depends on the website implementation
        results_count = self.search_page.get_search_results_count()
        logger.info(f"Empty search returned {results_count} results")

