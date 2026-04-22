from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.logger import logger
class ProductPage(BasePage):
    PRODUCT_TITLE = (By.ID, "productTitle")
    PRODUCT_PRICE = (By.XPATH, "//span[@class='a-price-whole']")
    ADD_TO_CART_BUTTON = (By.ID, "add-to-cart-button")
    BRAND = (By.ID, "bylineInfo")
    AVAILABILITY = (By.ID, "availability")
    def get_product_title(self) -> str:
        return self.get_text(*self.PRODUCT_TITLE)       
    def get_price(self) -> str:
        try:
            return f"${self.get_text(*self.PRODUCT_PRICE)}"
        except Exception:
            return
    def get_brand(self) -> str:
        try:
            return self.get_text(*self.BRAND)
        except Exception:
            return "Unknown"
    def is_loaded(self) -> bool:
        return self.is_element_present(*self.PRODUCT_TITLE)
    def is_add_to_cart_visible(self) -> bool:
        return self.is_element_present(*self.ADD_TO_CART_BTN)
    def get_all_details(self) -> dict:
        details = {
            "title": self.get_title(),
            "price": self.get_price(),
            "brand": self.get_brand(),
            
        }
