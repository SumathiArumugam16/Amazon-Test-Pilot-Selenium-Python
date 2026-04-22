import pytest
from utils.driver_factory import create_driver
from utils.reporter import build_result, save_results, huild_results
from utils.logger import logger
from pages.home_page import HomePage
from pages.search_page import SearchPage
from pages.product_page import ProductPage

_results = []
@pytest.fixture(scope="function")
def driver():
    d = create_driver()
    yield d
    d.quit()
@pytest.fixture(scope="function")
def search_page(driver):
    return SearchPage(driver)
@pytest.fixture(scope="function")
def home_page(driver):
    return HomePage(driver)
@pytest.fixture(scope="function")
def product_page(driver):
    return ProductPage(driver)
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome
    if report.when == "call":
        status = "PASSED" if report.passed else "FAILED"
        result = build_result(item.name, status, report.duration)
        _results.append(result)
    if report.failed:
        driver.item.funcargs.get("driver")
        if  driver:
            HomePage(driver).capture_screenshot(f"FAIL{item.name}")
def pytest_sessionfinish(session, exitstatus):
    if _results:
        save_results(_results)