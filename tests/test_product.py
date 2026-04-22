import pytest
from pages.home_page import HomePage
from pages.search_page import SearchPage
from pages.product_page import ProductPage
class TestProductPage:
    def test_product_page_load(self, driver):
        home = HomePage(driver)
        HomePage(driver).load()
        HomePage(driver).search("laptop")
        SearchPage(driver).click_first_product()
        assert ProductPage(driver).is_loaded(), "Product page did not load successfully"
    def test_product_title_shown(self, driver):
        HomePage(driver).load()
        HomePage(driver).search("laptop")
        SearchPage(driver).click_first_product()
        title = ProductPage(driver).get_title()
        assert len(title) > 0, "Product title is not displayed on the product page"