"""
wait_util.py – Centralised explicit-wait and fluent-wait helpers.

All methods accept a driver instance so they work safely in parallel
(no global state). Import and call directly from page objects or tests.
"""

from __future__ import annotations

import time
from typing import Callable, TypeVar

from selenium.common.exceptions import (
    NoSuchElementException,
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.config import EXPLICIT_WAIT, FLUENT_POLL
from utils.logger import get_logger

log   = get_logger(__name__)
T     = TypeVar("T")


# ── Wait factory ──────────────────────────────────────────────────────────────

def _wait(driver: WebDriver, timeout: int | None = None) -> WebDriverWait:
    return WebDriverWait(driver, timeout or EXPLICIT_WAIT)


# ── Visibility ────────────────────────────────────────────────────────────────

def wait_for_visible(
    driver: WebDriver,
    locator: tuple[str, str],
    timeout: int | None = None,
) -> WebElement:
    """Wait until *locator* is visible and return the element."""
    return _wait(driver, timeout).until(EC.visibility_of_element_located(locator))


def wait_for_visible_element(
    driver: WebDriver,
    element: WebElement,
    timeout: int | None = None,
) -> WebElement:
    return _wait(driver, timeout).until(EC.visibility_of(element))


# ── Clickability ──────────────────────────────────────────────────────────────

def wait_for_clickable(
    driver: WebDriver,
    locator: tuple[str, str],
    timeout: int | None = None,
) -> WebElement:
    """Wait until *locator* is clickable and return the element."""
    return _wait(driver, timeout).until(EC.element_to_be_clickable(locator))


# ── Invisibility ──────────────────────────────────────────────────────────────

def wait_for_invisible(
    driver: WebDriver,
    locator: tuple[str, str],
    timeout: int | None = None,
) -> bool:
    return _wait(driver, timeout).until(EC.invisibility_of_element_located(locator))


# ── Presence ──────────────────────────────────────────────────────────────────

def wait_for_presence(
    driver: WebDriver,
    locator: tuple[str, str],
    timeout: int | None = None,
) -> WebElement:
    return _wait(driver, timeout).until(EC.presence_of_element_located(locator))


def wait_for_all_present(
    driver: WebDriver,
    locator: tuple[str, str],
    timeout: int | None = None,
) -> list[WebElement]:
    return _wait(driver, timeout).until(EC.presence_of_all_elements_located(locator))


# ── URL / Title ───────────────────────────────────────────────────────────────

def wait_for_url_contains(
    driver: WebDriver,
    fragment: str,
    timeout: int | None = None,
) -> bool:
    return _wait(driver, timeout).until(EC.url_contains(fragment))


def wait_for_title_contains(
    driver: WebDriver,
    title: str,
    timeout: int | None = None,
) -> bool:
    return _wait(driver, timeout).until(EC.title_contains(title))


# ── Text ──────────────────────────────────────────────────────────────────────

def wait_for_text(
    driver: WebDriver,
    locator: tuple[str, str],
    text: str,
    timeout: int | None = None,
) -> bool:
    return _wait(driver, timeout).until(
        EC.text_to_be_present_in_element(locator, text)
    )


# ── Alert ─────────────────────────────────────────────────────────────────────

def wait_for_alert(driver: WebDriver, timeout: int | None = None):
    return _wait(driver, timeout).until(EC.alert_is_present())


# ── Fluent wait (custom condition) ────────────────────────────────────────────

def fluent_wait(
    driver: WebDriver,
    condition: Callable[[WebDriver], T],
    timeout: int | None = None,
    poll: float | None = None,
) -> T:
    """
    Fluent wait with configurable polling and ignored exceptions.

    Args:
        driver:    Active WebDriver.
        condition: Callable that takes driver and returns truthy/falsy.
        timeout:   Override default explicit wait timeout.
        poll:      Polling interval in seconds.

    Returns:
        The truthy result of *condition*.
    """
    return (
        WebDriverWait(
            driver,
            timeout or EXPLICIT_WAIT,
            poll_frequency=poll or FLUENT_POLL,
            ignored_exceptions=[NoSuchElementException, StaleElementReferenceException],
        ).until(condition)
    )


# ── Hard pause (use sparingly) ────────────────────────────────────────────────

def pause(seconds: float) -> None:
    """Sleep for *seconds*. Prefer explicit waits; use this only as a last resort."""
    log.debug("Pausing for %.1f second(s)", seconds)
    time.sleep(seconds)
