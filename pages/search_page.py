from typing import List, Dict
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.logger import logger

class SearchPage(BasePage):
    PRODUCT_TITLES = (By.XPATH, "//span[@class='a-size-medium a-color-base a-text-normal']")
    PRODUCT_PRICES = (By.XPATH, "//span[@class='a-price-whole']")
    FIRST_PRODUCT = (By.XPATH, "(//div[@data-component-type='s-search-result'])[1]")
    No_RESULTS = (By.XPATH, "//span[contains(text(),'No results for')]")
    FILTER_SIDEBAR = (By.ID, "s-refinements")
    def get_product_titles(self) -> List[str]:
        elements = self.driver.find_elements(*self.PRODUCT_TITLES)
        return [el.text.strip() for el in elements if el.text.strip()]
    def get_product_prices(self) -> List[str]:
        elements = self.driver.find_elements(*self.PRODUCT_PRICES)
        return [f" ${el.text.strip()}" for el in elements if el.text.strip()]
    def click_first_product(self):
        self.click(*self.FIRST_PRODUCT)
    def has_results(self) -> bool:
        return (len(self.driver.find_elements(*self.PRODUCT_TITLES)) > 0 and
                not self.is_element_present(*self.No_RESULTS))
    def is_filter_visible(self) -> bool:
        return self.is_element_present(*self.FILTER_SIDEBAR)