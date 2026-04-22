from httpx import options
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from config import HEADLESS, BROWSER_TIMEOUT, IMPLICIT_WAIT

def get_chrome_options(): #set of instructions for the browser to run in a specific way
    options = Options() #empty sandbox
 
    if HEADLESS:
        options.add_argument("--headless=new") #run in headless mode (without opening a browser window)
        options.add_argument("--disable-gpu") #disable GPU acceleration (not needed in headless mode)
        options.add_argument("--window-size=1920,1080") #set window size for headless mode (optional)
        options.add_argument("--no-sandbox") #disable sandboxing (not needed in headless mode)
        options.add_argument("--disable-dev-shm-usage") #disable shared memory usage (not needed in headless mode)
        options.add_argument("--disable-blink-features=AutomationControlled") #disable automation control features (optional)
        options.add_experimental_option("excludeSwitches", ["enable-automation"]) #exclude automation switches (optional)
        options.add_experimental_option('useAutomationExtension', False) #disable automation extension (optional)
        options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36") #set user agent to mimic a real browser (optional)
    return options

def create_driver():
    options = get_chrome_options()
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
        "source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"})
                       
    driver.implicitly_wait(IMPLICIT_WAIT) #set implicit wait time for finding elements
    driver.set_page_load_timeout(BROWSER_TIMEOUT) #set page load timeout
    return driver