import pytest
from pages.home_page import HomePage

class TestHomePage:
    def test_homepage_loads(self, driver):
        page = HomePage(driver)
        page.load
        assert page.is_loaded(), "Home page did not load successfully"
    def test_title_contains_amazon(self, driver):
        page = HomePage(driver)
        page.load()
        assert page.assert_title_contains("Amazon")
    def test_logo_visible(self, driver):
        page = HomePage(driver)
        page.load()
        assert page.is_logo_visible(), "Amazon logo is not visible on the home page"
    def test_cart_visible(self, driver):
        page = HomePage(driver)
        page.load()
        assert page.is_cart_visible(), "Cart icon is not visible on the home page"
        