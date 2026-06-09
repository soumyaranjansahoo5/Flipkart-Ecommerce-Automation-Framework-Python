"""
conftest.py – Shared pytest fixtures and hooks for the
Flipkart E-Commerce Selenium Automation Framework.

Responsibilities:
  • Initialise / quit WebDriver for each test (function-scoped).
  • Capture screenshot on failure and attach to both Allure and pytest-html.
  • Add Allure environment metadata.
  • Expose page-object fixtures so tests import nothing directly.
"""

from __future__ import annotations

import os
import pytest
import allure

from utils.driver_factory import get_driver
from utils.screenshot_util import capture_screenshot, get_screenshot_as_base64
from utils.logger import get_logger
from config.config import (
    BASE_URL, BROWSER, HEADLESS,
    SCREENSHOT_ON_FAIL, ALLURE_RESULTS_DIR,
)

log = get_logger(__name__)


# ── Driver fixture ────────────────────────────────────────────────────────────

@pytest.fixture(scope="function")
def driver(request):
    """
    Function-scoped WebDriver fixture.

    Yields a configured driver, then quits it after the test.
    Attaches a screenshot to the Allure report on failure.
    """
    log.info("═══ SETUP: %s ═══", request.node.name)
    _driver = get_driver()
    yield _driver

    # ── Teardown ──────────────────────────────────────────────────────────────
    if request.node.rep_call.failed if hasattr(request.node, "rep_call") else False:
        if SCREENSHOT_ON_FAIL:
            test_name = request.node.name
            path = capture_screenshot(_driver, test_name)
            if path:
                with open(path, "rb") as f:
                    allure.attach(
                        f.read(),
                        name=f"FAIL – {test_name}",
                        attachment_type=allure.attachment_type.PNG,
                    )
                log.info("Screenshot attached to Allure report.")

    log.info("═══ TEARDOWN: %s ═══", request.node.name)
    _driver.quit()


# ── pytest hooks ─────────────────────────────────────────────────────────────

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Store test outcome on the item so the driver fixture can access it."""
    outcome = yield
    rep     = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


# ── Page-object fixtures ──────────────────────────────────────────────────────

@pytest.fixture
def home_page(driver):
    from pages.home_page import HomePage
    return HomePage(driver)


@pytest.fixture
def login_page(driver):
    from pages.login_page import LoginPage
    return LoginPage(driver)


@pytest.fixture
def search_results_page(driver):
    from pages.search_results_page import SearchResultsPage
    return SearchResultsPage(driver)


@pytest.fixture
def product_page(driver):
    from pages.product_page import ProductPage
    return ProductPage(driver)


@pytest.fixture
def cart_page(driver):
    from pages.cart_page import CartPage
    return CartPage(driver)


@pytest.fixture
def wishlist_page(driver):
    from pages.wishlist_page import WishlistPage
    return WishlistPage(driver)


# ── Allure environment info ───────────────────────────────────────────────────

def pytest_configure(config):
    """Write allure environment.properties once per session."""
    os.makedirs(ALLURE_RESULTS_DIR, exist_ok=True)
    env_file = os.path.join(ALLURE_RESULTS_DIR, "environment.properties")
    with open(env_file, "w") as f:
        f.write(f"Application=Flipkart\n")
        f.write(f"URL={BASE_URL}\n")
        f.write(f"Browser={BROWSER.title()}\n")
        f.write(f"Headless={HEADLESS}\n")
        f.write(f"Python.Version={os.popen('python --version').read().strip()}\n")
        f.write(f"Framework=Selenium+PyTest\n")


# ── pytest-html report customisation ─────────────────────────────────────────

def pytest_html_report_title(report):
    report.title = "Flipkart E-Commerce Automation Report"


def pytest_html_results_summary(prefix, summary, postfix):
    prefix.extend(["<p>Project: Flipkart E-Commerce Automation</p>"])
    prefix.extend([f"<p>Browser: {BROWSER.title()} | Headless: {HEADLESS}</p>"])
