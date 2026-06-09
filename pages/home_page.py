"""
home_page.py – Page Object for the Flipkart Home Page.
URL: https://www.flipkart.com
"""

from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage
from utils.logger import get_logger

log = get_logger(__name__)


class HomePage(BasePage):
    """Page Object for https://www.flipkart.com"""

    # ── Locators ──────────────────────────────────────────────────────────────

    # Login popup (appears on first visit)
    _LOGIN_POPUP_CLOSE   = (By.XPATH, "//button[contains(@class,'_2KpZ6l _2doB4z')]")
    _POPUP_CLOSE_ALT     = (By.XPATH, "//button[text()='✕']")
    _POPUP_CLOSE_SPAN    = (By.XPATH, "//span[contains(@class,'_30XB9v')]")

    # Search
    _SEARCH_BOX          = (By.XPATH, "//input[@class='Pke_EE' or @name='q' or @title='Search for Products, Brands and More']")
    _SEARCH_BUTTON       = (By.XPATH, "//button[@type='submit' and contains(@class,'L0Z3Pu')]")

    # Login / Account
    _LOGIN_BTN_HEADER    = (By.XPATH, "//a[contains(@class,'_1H3VIs') and text()='Login']")
    _ACCOUNT_HEADER      = (By.XPATH, "//div[contains(@class,'_3v4DCM')]")

    # Navigation links
    _BECOME_SELLER_LINK  = (By.XPATH, "//a[contains(text(),'Become a Seller')]")
    _MORE_DROPDOWN       = (By.XPATH, "//span[contains(text(),'More')]")

    # Category banners
    _CATEGORY_ITEMS      = (By.XPATH, "//a[@class='_1ExFSV' or contains(@class,'IZBVkU')]//div")

    # Flash sale / promotional banners
    _FLASH_SALE_BANNER   = (By.XPATH, "//div[contains(@class,'_3KKJNV')]//a")

    # Cart icon
    _CART_ICON           = (By.XPATH, "//a[@href='/viewcart']")
    _CART_COUNT          = (By.XPATH, "//a[@href='/viewcart']//span[contains(@class,'countWithoutIcon')]")

    # Flipkart logo
    _LOGO                = (By.XPATH, "//a[@class='_1NLMGE']//img | //img[contains(@alt,'Flipkart')]")

    # ── Actions ───────────────────────────────────────────────────────────────

    def open(self) -> "HomePage":
        """Navigate to the Flipkart home page."""
        from config.config import BASE_URL
        super().open(BASE_URL)
        log.info("Opened Flipkart home page")
        self.close_login_popup()
        return self

    def close_login_popup(self) -> "HomePage":
        """Dismiss the login popup if it appears."""
        for locator in [self._LOGIN_POPUP_CLOSE, self._POPUP_CLOSE_ALT, self._POPUP_CLOSE_SPAN]:
            try:
                if self.element_exists(locator):
                    self.click(locator)
                    log.info("Login popup closed")
                    self.pause(0.5)
                    return self
            except Exception:
                continue
        log.debug("No login popup found – continuing.")
        return self

    def search(self, query: str) -> "SearchResultsPage":
        """Type *query* in the search box, submit, and return SearchResultsPage."""
        from pages.search_results_page import SearchResultsPage
        log.info("Searching for: '%s'", query)
        self.type_text(self._SEARCH_BOX, query)
        self.press_enter(self._SEARCH_BOX)
        self.wait_for_url("search?q=", timeout=15)
        return SearchResultsPage(self.driver)

    def click_cart_icon(self) -> "CartPage":
        """Click the cart icon in the header."""
        from pages.cart_page import CartPage
        log.info("Clicking Cart icon")
        self.click(self._CART_ICON)
        return CartPage(self.driver)

    def click_login(self) -> "LoginPage":
        """Click the Login button in the header."""
        from pages.login_page import LoginPage
        log.info("Clicking Login in header")
        self.click(self._LOGIN_BTN_HEADER)
        return LoginPage(self.driver)

    # ── Assertions / Getters ──────────────────────────────────────────────────

    def is_home_page_displayed(self) -> bool:
        """Check that the Flipkart logo is visible."""
        return self.element_exists(self._LOGO) or "flipkart" in self.get_current_url()

    def get_search_placeholder(self) -> str:
        return self.get_attribute(self._SEARCH_BOX, "placeholder")

    def get_cart_count(self) -> str:
        try:
            return self.get_text(self._CART_COUNT)
        except Exception:
            return "0"

    def get_page_title(self) -> str:
        return self.get_title()
