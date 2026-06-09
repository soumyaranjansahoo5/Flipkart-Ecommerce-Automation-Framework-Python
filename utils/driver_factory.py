"""
driver_factory.py – Creates and configures WebDriver instances.

Supports Chrome, Firefox, and Edge with optional headless mode.
Uses webdriver-manager for automatic driver binary management.
Thread-safe via per-call instantiation (used with pytest fixtures).
"""

import logging
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from config.config import (
    BROWSER, HEADLESS, IMPLICIT_WAIT,
    PAGE_LOAD_TIMEOUT, WINDOW_WIDTH, WINDOW_HEIGHT,
)

log = logging.getLogger(__name__)


def get_driver() -> webdriver.Remote:
    """
    Initialise and return a configured WebDriver instance.

    Returns:
        webdriver.Remote: A ready-to-use browser driver.

    Raises:
        ValueError: If an unsupported browser name is provided.
    """
    log.info("Initialising '%s' driver | headless=%s", BROWSER, HEADLESS)

    if BROWSER == "chrome":
        driver = _create_chrome()
    elif BROWSER == "firefox":
        driver = _create_firefox()
    elif BROWSER == "edge":
        driver = _create_edge()
    else:
        raise ValueError(
            f"Unsupported browser: '{BROWSER}'. "
            "Valid options: chrome, firefox, edge"
        )

    driver.implicitly_wait(IMPLICIT_WAIT)
    driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
    driver.maximize_window()

    log.info("WebDriver initialised successfully.")
    return driver


# ── Browser factories ─────────────────────────────────────────────────────

def _create_chrome() -> webdriver.Chrome:
    opts = ChromeOptions()
    if HEADLESS:
        opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--disable-gpu")
    opts.add_argument(f"--window-size={WINDOW_WIDTH},{WINDOW_HEIGHT}")
    opts.add_argument("--disable-blink-features=AutomationControlled")
    opts.add_argument("--disable-extensions")
    opts.add_argument("--disable-infobars")
    opts.add_argument("--remote-allow-origins=*")
    opts.add_experimental_option("excludeSwitches", ["enable-automation"])
    opts.add_experimental_option("useAutomationExtension", False)
    # Suppress "Save password" popups
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
    }
    opts.add_experimental_option("prefs", prefs)
    service = ChromeService(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=opts)


def _create_firefox() -> webdriver.Firefox:
    opts = FirefoxOptions()
    if HEADLESS:
        opts.add_argument("--headless")
    opts.add_argument(f"--width={WINDOW_WIDTH}")
    opts.add_argument(f"--height={WINDOW_HEIGHT}")
    service = FirefoxService(GeckoDriverManager().install())
    return webdriver.Firefox(service=service, options=opts)


def _create_edge() -> webdriver.Edge:
    opts = EdgeOptions()
    if HEADLESS:
        opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument(f"--window-size={WINDOW_WIDTH},{WINDOW_HEIGHT}")
    service = EdgeService(EdgeChromiumDriverManager().install())
    return webdriver.Edge(service=service, options=opts)
