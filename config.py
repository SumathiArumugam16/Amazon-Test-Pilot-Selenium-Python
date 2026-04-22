import os

#Browser Settings
HEADLESS  = False
EXPLICIT_WAIT = 15
BROWSER_TIMEOUT = 30
IMPLICIT_WAIT = 5

#Website
BASE_URL = "https://www.amazon.in/"

#Test Data
SEARCH_KEYWORD = ["laptop", "mobile", "headphones"]

#Folder Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RESULTS_DIR = os.path.join(BASE_DIR, "results")
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "screenshots")
LOGS_DIR = os.path.join(BASE_DIR, "logs")

#Reports
CSV_REPORTS = os.path.join(RESULTS_DIR, "test_results.csv")
JSON_REPORTS = os.path.join(RESULTS_DIR, "test_results.json")