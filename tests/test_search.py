import pytest
from pages.home_page import HomePage
from pages.search_page import SearchPage
from config import SEARCH_TERMS

class TestSearch:
    def test_search_returns_result(self, driver):
        home = HomePage(driver)
        home.load()
        home.search("laptop")
        search = SearchPage(driver)
        assert search.has_results(), "Search did not return any results"
    def test_products_title_displayed(self, driver):
        home = HomePage(driver)
        home.load()
        home.search("laptop")
        search = SearchPage(driver)
        assert len(search.get_product_titles()) > 0, "Product titles are not displayed in search results"
    @pytest.mark.parametrize("keyword", SEARCH_TERMS)
    def test_multiple_keyword(self, driver, keyword):
        home = HomePage(driver)
        home.load()
        home.search(keyword)
        search = SearchPage(driver)
        assert search.has_results(), f"Search for '{keyword}' did not return any results"
        
    