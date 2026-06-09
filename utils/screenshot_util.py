"""
screenshot_util.py – Utility to capture and save browser screenshots.

Called automatically on test failure via the pytest conftest fixture,
and also available manually inside test steps for inline captures.
"""

import os
from datetime import datetime
from selenium.webdriver.remote.webdriver import WebDriver
from utils.logger import get_logger

log = get_logger(__name__)


def capture_screenshot(driver: WebDriver, test_name: str) -> str | None:
    """
    Take a full-page screenshot and save it to the screenshots directory.

    Args:
        driver:     Active WebDriver instance.
        test_name:  Name used as part of the file name (spaces → underscores).

    Returns:
        str: Absolute path to the saved screenshot, or None on failure.
    """
    if driver is None:
        log.warning("Screenshot skipped – driver is None.")
        return None

    from config.config import SCREENSHOT_DIR

    os.makedirs(SCREENSHOT_DIR, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = test_name.replace(" ", "_").replace("/", "_").replace("\\", "_")
    filename  = f"{safe_name}_{timestamp}.png"
    filepath  = os.path.join(SCREENSHOT_DIR, filename)

    try:
        driver.save_screenshot(filepath)
        log.info("Screenshot saved: %s", filepath)
        return filepath
    except Exception as exc:
        log.error("Failed to capture screenshot for '%s': %s", test_name, exc)
        return None


def get_screenshot_as_base64(driver: WebDriver) -> str | None:
    """
    Return the current page screenshot as a Base64-encoded string.
    Useful for embedding inline in Allure / pytest-html reports.

    Args:
        driver: Active WebDriver instance.

    Returns:
        str: Base64 string, or None on error.
    """
    try:
        return driver.get_screenshot_as_base64()
    except Exception as exc:
        log.error("Failed to capture Base64 screenshot: %s", exc)
        return None
