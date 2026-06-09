"""
base_page.py – Abstract base class for all Page Object classes.

Every page object inherits from BasePage, which encapsulates all raw
Selenium interactions so that page classes never call the WebDriver API
directly.  All element interactions go through explicit waits.
"""

from __future__ import annotations

import time
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import (
    NoSuchElementException,
    StaleElementReferenceException,
    ElementNotInteractableException,
)

from utils import wait_util as W
from utils.logger import get_logger

log = get_logger(__name__)


class BasePage:
    """
    Base Page Object.

    Args:
        driver: Active WebDriver instance (injected by the pytest fixture).
    """

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver

    # ── Navigation ────────────────────────────────────────────────────────────

    def open(self, url: str) -> None:
        log.info("Navigating to: %s", url)
        self.driver.get(url)

    def get_current_url(self) -> str:
        return self.driver.current_url

    def get_title(self) -> str:
        return self.driver.title

    def refresh(self) -> None:
        self.driver.refresh()

    def go_back(self) -> None:
        self.driver.back()

    def go_forward(self) -> None:
        self.driver.forward()

    # ── Find ──────────────────────────────────────────────────────────────────

    def find(self, locator: tuple[str, str]) -> WebElement:
        return W.wait_for_visible(self.driver, locator)

    def find_all(self, locator: tuple[str, str]) -> list[WebElement]:
        return W.wait_for_all_present(self.driver, locator)

    def find_clickable(self, locator: tuple[str, str]) -> WebElement:
        return W.wait_for_clickable(self.driver, locator)

    def is_visible(self, locator: tuple[str, str]) -> bool:
        try:
            return self.driver.find_element(*locator).is_displayed()
        except (NoSuchElementException, StaleElementReferenceException):
            return False

    def element_exists(self, locator: tuple[str, str]) -> bool:
        return len(self.driver.find_elements(*locator)) > 0

    def count_elements(self, locator: tuple[str, str]) -> int:
        return len(self.driver.find_elements(*locator))

    # ── Click ─────────────────────────────────────────────────────────────────

    def click(self, locator: tuple[str, str]) -> None:
        el = self.find_clickable(locator)
        el.click()
        log.debug("Clicked: %s", locator)

    def js_click(self, locator: tuple[str, str]) -> None:
        el = self.find(locator)
        self.driver.execute_script("arguments[0].click();", el)
        log.debug("JS-clicked: %s", locator)

    def click_element(self, element: WebElement) -> None:
        element.click()

    # ── Type ──────────────────────────────────────────────────────────────────

    def type_text(self, locator: tuple[str, str], text: str) -> None:
        el = self.find(locator)
        el.clear()
        el.send_keys(text)
        log.debug("Typed '%s' into: %s", text, locator)

    def clear_and_type(self, locator: tuple[str, str], text: str) -> None:
        el = self.find(locator)
        el.click()
        el.send_keys(Keys.CONTROL + "a")
        el.send_keys(Keys.DELETE)
        el.send_keys(text)
        log.debug("Cleared and typed '%s' into: %s", text, locator)

    def press_enter(self, locator: tuple[str, str]) -> None:
        self.find(locator).send_keys(Keys.RETURN)

    def type_and_submit(self, locator: tuple[str, str], text: str) -> None:
        el = self.find(locator)
        el.clear()
        el.send_keys(text)
        el.send_keys(Keys.RETURN)

    # ── Read ──────────────────────────────────────────────────────────────────

    def get_text(self, locator: tuple[str, str]) -> str:
        text = self.find(locator).text.strip()
        log.debug("Got text '%s' from: %s", text, locator)
        return text

    def get_attribute(self, locator: tuple[str, str], attr: str) -> str:
        return self.find(locator).get_attribute(attr) or ""

    def get_value(self, locator: tuple[str, str]) -> str:
        return self.get_attribute(locator, "value")

    def get_all_texts(self, locator: tuple[str, str]) -> list[str]:
        return [el.text.strip() for el in self.find_all(locator) if el.text.strip()]

    # ── Dropdown (HTML <select>) ──────────────────────────────────────────────

    def select_by_text(self, locator: tuple[str, str], text: str) -> None:
        Select(self.find(locator)).select_by_visible_text(text)
        log.debug("Selected '%s' from dropdown: %s", text, locator)

    def select_by_value(self, locator: tuple[str, str], value: str) -> None:
        Select(self.find(locator)).select_by_value(value)

    def get_selected_option(self, locator: tuple[str, str]) -> str:
        return Select(self.find(locator)).first_selected_option.text

    # ── Scroll ────────────────────────────────────────────────────────────────

    def scroll_into_view(self, locator: tuple[str, str]) -> None:
        el = self.find(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", el
        )

    def scroll_to_top(self) -> None:
        self.driver.execute_script("window.scrollTo(0, 0);")

    def scroll_to_bottom(self) -> None:
        self.driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight);"
        )

    def scroll_by(self, x: int = 0, y: int = 300) -> None:
        self.driver.execute_script(f"window.scrollBy({x}, {y});")

    # ── Actions (hover, drag) ─────────────────────────────────────────────────

    def hover(self, locator: tuple[str, str]) -> None:
        el = self.find(locator)
        ActionChains(self.driver).move_to_element(el).perform()
        log.debug("Hovered over: %s", locator)

    # ── Waits ─────────────────────────────────────────────────────────────────

    def wait_for_url(self, fragment: str, timeout: int = 15) -> bool:
        return W.wait_for_url_contains(self.driver, fragment, timeout)

    def wait_for_invisible(self, locator: tuple[str, str]) -> bool:
        return W.wait_for_invisible(self.driver, locator)

    def pause(self, seconds: float = 1.0) -> None:
        W.pause(seconds)

    # ── Alert ─────────────────────────────────────────────────────────────────

    def accept_alert(self) -> str:
        alert = W.wait_for_alert(self.driver)
        text  = alert.text
        alert.accept()
        return text

    def dismiss_alert(self) -> str:
        alert = W.wait_for_alert(self.driver)
        text  = alert.text
        alert.dismiss()
        return text

    # ── JavaScript ────────────────────────────────────────────────────────────

    def execute_js(self, script: str, *args):
        return self.driver.execute_script(script, *args)

    # ── Window / Frame ────────────────────────────────────────────────────────

    def switch_to_new_window(self) -> None:
        main = self.driver.current_window_handle
        for handle in self.driver.window_handles:
            if handle != main:
                self.driver.switch_to.window(handle)
                break

    def close_current_window_and_switch_back(self) -> None:
        self.driver.close()
        self.driver.switch_to.window(self.driver.window_handles[0])

    def switch_to_frame(self, locator: tuple[str, str]) -> None:
        self.driver.switch_to.frame(self.find(locator))

    def switch_to_default(self) -> None:
        self.driver.switch_to.default_content()
