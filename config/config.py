"""
config.py – Central configuration for the Flipkart Selenium Automation Framework.

All settings here can be overridden by environment variables or a local
.env file so that CI/CD pipelines never need to edit source files.
"""

import os
from dotenv import load_dotenv

# Load optional .env file (never commit it to Git)
load_dotenv()

# ── Application URLs ───────────────────────────────────────────────────────
BASE_URL            = os.getenv("BASE_URL",     "https://www.flipkart.com")
SEARCH_URL          = os.getenv("SEARCH_URL",   "https://www.flipkart.com/search?q=")
LOGIN_URL           = os.getenv("LOGIN_URL",    "https://www.flipkart.com")

# ── Test Credentials ──────────────────────────────────────────────────────
# WARNING: Never hard-code real credentials. Use environment variables.
TEST_EMAIL          = os.getenv("TEST_EMAIL",    "your_test_email@gmail.com")
TEST_PASSWORD       = os.getenv("TEST_PASSWORD", "YourTestPassword@123")

# ── Browser Settings ─────────────────────────────────────────────────────
BROWSER             = os.getenv("BROWSER",  "chrome").lower()
HEADLESS            = os.getenv("HEADLESS", "false").lower() == "true"
WINDOW_WIDTH        = int(os.getenv("WINDOW_WIDTH",  "1920"))
WINDOW_HEIGHT       = int(os.getenv("WINDOW_HEIGHT", "1080"))

# ── Timeouts (seconds) ───────────────────────────────────────────────────
IMPLICIT_WAIT       = int(os.getenv("IMPLICIT_WAIT",    "10"))
EXPLICIT_WAIT       = int(os.getenv("EXPLICIT_WAIT",    "20"))
PAGE_LOAD_TIMEOUT   = int(os.getenv("PAGE_LOAD_TIMEOUT","30"))
FLUENT_POLL         = float(os.getenv("FLUENT_POLL",    "0.5"))

# ── Screenshot ────────────────────────────────────────────────────────────
SCREENSHOT_ON_FAIL  = os.getenv("SCREENSHOT_ON_FAIL", "true").lower() == "true"
SCREENSHOT_DIR      = os.getenv("SCREENSHOT_DIR",     "reports/screenshots")

# ── Reports ───────────────────────────────────────────────────────────────
REPORT_DIR          = os.getenv("REPORT_DIR",          "reports")
HTML_REPORT_PATH    = os.getenv("HTML_REPORT_PATH",    "reports/flipkart_report.html")
ALLURE_RESULTS_DIR  = os.getenv("ALLURE_RESULTS_DIR",  "reports/allure-results")

# ── Logging ───────────────────────────────────────────────────────────────
LOG_DIR             = os.getenv("LOG_DIR",   "logs")
LOG_LEVEL           = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE            = os.getenv("LOG_FILE",  "logs/flipkart_automation.log")

# ── Test Data ────────────────────────────────────────────────────────────
TESTDATA_DIR        = os.getenv("TESTDATA_DIR",  "testdata")
EXCEL_FILE          = os.getenv("EXCEL_FILE",    "testdata/FlipkartTestData.xlsx")

# ── Retry ────────────────────────────────────────────────────────────────
RETRY_COUNT         = int(os.getenv("RETRY_COUNT", "1"))

# ── Search Terms (known Flipkart product categories) ─────────────────────
SEARCH_TERMS = {
    "mobile":   "Samsung Galaxy",
    "laptop":   "Dell Laptop",
    "tv":       "Samsung TV 55 inch",
    "earphone": "boAt earphones",
    "watch":    "Fastrack watch",
    "camera":   "Canon DSLR camera",
}

# ── Price Filter Ranges ───────────────────────────────────────────────────
PRICE_RANGES = {
    "budget":    (0,     10000),
    "mid":       (10000, 30000),
    "premium":   (30000, 100000),
}
