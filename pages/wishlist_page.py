"""
wishlist_page.py – Page Object for the Flipkart Wishlist page.
URL: https://www.flipkart.com/wishlist
"""

from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.logger import get_logger

log = get_logger(__name__)


class WishlistPage(BasePage):
    """Page Object for the Flipkart Wishlist."""

    # ── Locators ──────────────────────────────────────────────────────────────

    _WISHLIST_ITEMS      = (By.XPATH, "//div[contains(@class,'_1s_Smc')] | //div[contains(@class,'_3Oj5Xu')]")
    _ITEM_TITLES         = (By.XPATH, "//div[@class='_4rR01T'] | //div[contains(@class,'_2B099V')]")
    _ITEM_PRICES         = (By.XPATH, "//div[@class='_30jeq3']")
    _MOVE_TO_CART_BTNS   = (By.XPATH, "//button[contains(text(),'Move to Cart') or contains(text(),'Add to Cart')]")
    _REMOVE_BTNS         = (By.XPATH, "//button[contains(text(),'Remove')]")
    _EMPTY_WISHLIST_MSG  = (By.XPATH, "//div[contains(@class,'_3Oj5Xu') or contains(text(),'Your wishlist is empty')]")
    _WISHLIST_HEADER     = (By.XPATH, "//h1[contains(text(),'My Wishlist') or contains(text(),'Wishlist')]")
    _FIRST_ITEM_TITLE    = (By.XPATH, "(//div[@class='_4rR01T'] | //div[contains(@class,'_2B099V')])[1]")

    # ── Actions ───────────────────────────────────────────────────────────────

    def open(self) -> "WishlistPage":
        from config.config import BASE_URL
        log.info("Opening Wishlist page")
        super().open(BASE_URL + "/wishlist")
        self.pause(1.5)
        return self

    def move_first_item_to_cart(self) -> "WishlistPage":
        log.info("Moving first wishlist item to cart")
        if self.element_exists(self._MOVE_TO_CART_BTNS):
            btns = self.find_all(self._MOVE_TO_CART_BTNS)
            if btns:
                self.click_element(btns[0])
                self.pause(1.5)
        return self

    def remove_first_item(self) -> "WishlistPage":
        log.info("Removing first item from wishlist")
        if self.element_exists(self._REMOVE_BTNS):
            btns = self.find_all(self._REMOVE_BTNS)
            if btns:
                self.click_element(btns[0])
                self.pause(1.5)
        return self

    # ── Assertions / Getters ──────────────────────────────────────────────────

    def is_wishlist_page(self) -> bool:
        return "wishlist" in self.get_current_url()

    def is_wishlist_empty(self) -> bool:
        return (
            self.element_exists(self._EMPTY_WISHLIST_MSG)
            or self.get_wishlist_item_count() == 0
        )

    def get_wishlist_item_count(self) -> int:
        return self.count_elements(self._ITEM_TITLES)

    def get_wishlist_item_titles(self) -> list[str]:
        return self.get_all_texts(self._ITEM_TITLES)
