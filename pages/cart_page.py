"""
cart_page.py – Page Object for the Flipkart Shopping Cart.
URL: https://www.flipkart.com/viewcart
"""

from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage
from utils.logger import get_logger

log = get_logger(__name__)


class CartPage(BasePage):
    """Page Object for the Flipkart Cart."""

    # ── Locators ──────────────────────────────────────────────────────────────

    # Cart items
    _CART_ITEMS          = (By.XPATH, "//div[@class='_3dsJAO'] | //div[contains(@class,'_1AtVbE')]//div[@class='_3dsJAO']")
    _ITEM_TITLES         = (By.XPATH, "//div[@class='_2B099V'] | //a[contains(@class,'_2B099V')]")
    _ITEM_PRICES         = (By.XPATH, "//div[@class='_30jeq3'] | //span[@class='_30jeq3']")

    # Quantity controls
    _QTY_DECREASE        = (By.XPATH, "(//span[contains(@class,'_1xLPAb')])[1]")
    _QTY_INCREASE        = (By.XPATH, "(//span[contains(@class,'_1xLPAb')])[2]")
    _QTY_VALUE           = (By.XPATH, "//span[@class='_1xLPAb _2fN3Iy']")

    # Remove button
    _REMOVE_BTNS         = (By.XPATH, "//button[@class='_3dsJAO' and text()='Remove'] | //div[contains(@class,'_1UWTJ5')]//button[text()='Remove']")
    _FIRST_REMOVE_BTN    = (By.XPATH, "(//button[text()='Remove'] | //span[text()='Remove'])[1]")

    # Save for later
    _SAVE_FOR_LATER_BTNS = (By.XPATH, "//button[text()='Save For Later']")

    # Price summary
    _SUBTOTAL            = (By.XPATH, "//div[@class='_2B099V']//div[@class='_3qQ9m1'] | //span[@class='_2-ut9e']")
    _PRICE_DETAILS       = (By.XPATH, "//div[@class='_3B5nNt'] | //div[contains(@class,'_1Rk7D2')]")
    _TOTAL_AMOUNT        = (By.XPATH, "//div[@class='_3d00Pt']//div[@class='_30jeq3'] | //td[@class='_2B099V']//span[@class='_3_MlZ5']")
    _DELIVERY_CHARGE     = (By.XPATH, "//td[text()='Delivery Charges']/..//span[@class='_3_MlZ5']")
    _DISCOUNT_AMOUNT     = (By.XPATH, "//td[text()='Discount']/..//span[@class='_3_MlZ5']")

    # Place order / Checkout
    _PLACE_ORDER_BTN     = (By.XPATH, "//button[contains(@class,'_2KpZ6l') and text()='Place Order'] | //a[contains(@class,'_2KpZ6l') and text()='Place Order']")
    _CHECKOUT_BTN        = (By.XPATH, "//button[contains(text(),'Place Order')]")

    # Empty cart
    _EMPTY_CART_MSG      = (By.XPATH, "//div[@class='_3f-Mly' or contains(@class,'_3u3FI')]")
    _EMPTY_CART_IMG      = (By.XPATH, "//img[@class='_2s64_J' or contains(@alt,'empty cart')]")
    _CONTINUE_SHOPPING   = (By.XPATH, "//a[@class='_2KpZ6l _1PNovS _1Rj5nh' or contains(text(),'Continue Shopping')]")

    # Cart header
    _CART_HEADER         = (By.XPATH, "//span[@class='_3uDfOU' or contains(@class,'_2hLbP5')]")
    _ITEM_COUNT_LABEL    = (By.XPATH, "//span[@class='_3uDfOU']")

    # ── Actions ───────────────────────────────────────────────────────────────

    def open(self) -> "CartPage":
        from config.config import BASE_URL
        log.info("Opening cart page")
        super().open(BASE_URL + "/viewcart")
        self.pause(1.5)
        return self

    def remove_first_item(self) -> "CartPage":
        log.info("Removing first item from cart")
        if self.element_exists(self._FIRST_REMOVE_BTN):
            self.click(self._FIRST_REMOVE_BTN)
            self.pause(1.5)
        return self

    def remove_all_items(self) -> "CartPage":
        """Remove all items one by one until the cart is empty."""
        log.info("Removing all items from cart")
        while self.element_exists(self._FIRST_REMOVE_BTN):
            self.click(self._FIRST_REMOVE_BTN)
            self.pause(1.5)
        return self

    def click_place_order(self) -> "CartPage":
        log.info("Clicking Place Order")
        for locator in [self._PLACE_ORDER_BTN, self._CHECKOUT_BTN]:
            if self.element_exists(locator):
                self.click(locator)
                self.pause(2.0)
                return self
        return self

    def click_continue_shopping(self) -> "HomePage":
        from pages.home_page import HomePage
        log.info("Clicking Continue Shopping")
        self.click(self._CONTINUE_SHOPPING)
        return HomePage(self.driver)

    def save_first_item_for_later(self) -> "CartPage":
        log.info("Saving first item for later")
        if self.element_exists(self._SAVE_FOR_LATER_BTNS):
            btns = self.find_all(self._SAVE_FOR_LATER_BTNS)
            if btns:
                self.click_element(btns[0])
                self.pause(1.5)
        return self

    # ── Assertions / Getters ──────────────────────────────────────────────────

    def is_cart_page(self) -> bool:
        return "viewcart" in self.get_current_url() or "cart" in self.get_current_url()

    def is_cart_empty(self) -> bool:
        return (
            self.element_exists(self._EMPTY_CART_MSG)
            or self.element_exists(self._EMPTY_CART_IMG)
            or self.get_cart_item_count() == 0
        )

    def get_cart_item_count(self) -> int:
        return self.count_elements(self._ITEM_TITLES)

    def get_cart_item_titles(self) -> list[str]:
        return self.get_all_texts(self._ITEM_TITLES)

    def get_cart_item_prices(self) -> list[str]:
        return self.get_all_texts(self._ITEM_PRICES)

    def get_total_amount(self) -> str:
        try:
            return self.get_text(self._TOTAL_AMOUNT)
        except Exception:
            return ""

    def is_place_order_displayed(self) -> bool:
        return (
            self.element_exists(self._PLACE_ORDER_BTN)
            or self.element_exists(self._CHECKOUT_BTN)
        )

    def is_price_details_visible(self) -> bool:
        return self.element_exists(self._PRICE_DETAILS)

    def are_items_in_cart(self) -> bool:
        return self.get_cart_item_count() > 0
