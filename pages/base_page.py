import os
from datetime import datetime
from typing import List
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import(TimeoutException, NoSuchElementException)
from config import EXPLICIT_WAIT, SCREENSHOTS_DIR
from utils.logger import logger

def __init__(self, driver: webdriver.Chrome):
    self.driver = driver
    self.wait = WebDriverWait(self.driver, EXPLICIT_WAIT)
def open(self, url: str) -> None:
    logger.info(f"Opening URL: {url}")
    self.driver.get(url)
def get_title(self) -> str:
    return self.driver.title
def get_current_url(self) -> str:
    return self.driver.current_url
def wait_for_element(self, by: By, selector: str) -> WebElement:
    try:
        return self.wait.until(EC.presence_of_element_located((by, selector)))
    except TimeoutException:
        logger.error(f"Element not found: {selector}")
        raise
def wait_for_clickable(self, by: By, selector: str) -> WebElement:
    try:
        return self.wait.until(EC.element_to_be_clickable((by, selector)))
    except TimeoutException:
        logger.error(f"Element not clickable: {selector}")
        raise
def click(self, by: By, selector: str) -> None:
    element = self.wait_for_clickable(by, selector)
    element.click()
    logger.info(f"Clicked on element: {selector}")
def type_text(self, by: By, selector: str, text: str) -> None:
    element = self.wait_for_element(by, selector)
    element.clear()
    element.send_keys(text)
    logger.info(f"Typed text into element: {selector}")
def press_enter(self, by: By, selector: str) -> None:
    element = self.wait_for_element(by, selector)
    element.send_keys(Keys.RETURN)
def get_text(self, by: By, selector: str) -> str:
    return self.wait_for_element(by, selector).text.strip()
def is_element_present(self, by: By, selector: str) -> bool:
    try:
        self.driver.find_element(by, selector)
        return True
    except NoSuchElementException:
        return False
def take_screenshot(self, name: str) -> None:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{name}_{timestamp}.png"
    filepath = os.path.join(SCREENSHOTS_DIR, filename)
    self.driver.save_screenshot(filepath)
    logger.info(f"Screenshot saved: {filepath}")
    return 
def assert_title_contains(self, keyword: str) -> bool:
    return keyword.lower() in self.get_title().lower()
def assert_url_contains(self, keyword: str) -> bool:
    return keyword.lower() in self.get_current_url().lower()