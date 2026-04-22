from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config import BASE_URL
from utils.logger import logger

class HomePage(BasePage):
    SEARCH_BOX = (By.ID, :"twotabsearchtexybox")
    SEARCH_BUTTON = (By.ID, :"nav-search-submit-button")
    LOGO = (By.ID, :"nav-logo")
    CART_ICON = (By.ID, :"nav-cart")
    SIGN_IN = (By.ID, :"nav-link-accountList")
    def load(self):
        self.open(BASE_URL)
        logger.info("Home page loaded")
        return self
    def search(self, keyword:str):
        self.type_text(*self.SEARCH_BOX, text=keyword)
        self.click(*self.SEARCH_BUTTON)
        logger.info(f"Searched for: {keyword}")
    def is_loaded(self) -> bool:
        return (self.assert_title_contains("Amazon") and
                self.is_element_present(*self.SEARCH_BOX))
    def is_logo_visible(self) -> bool:
        return self.is_element_present(*self.LOGO)
    def is_cart_visible(self) -> bool:
        return self.is_element_present(*self.CART_ICON)
                