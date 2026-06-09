"""
product_page.py – Page Object for Flipkart Product Detail Page.
URL: https://www.flipkart.com/product/<slug>/p/<id>
"""

from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage
from utils.logger import get_logger

log = get_logger(__name__)


class ProductPage(BasePage):
    """Page Object for an individual Flipkart product detail page."""

    # ── Locators ──────────────────────────────────────────────────────────────

    # Product title
    _PRODUCT_TITLE      = (By.XPATH, "//span[@class='B_NuCI'] | //h1[@class='yhB1nd']")

    # Price
    _PRICE              = (By.XPATH, "//div[@class='_30jeq3 _16Jk6d'] | //div[@class='_30jeq3']")
    _ORIGINAL_PRICE     = (By.XPATH, "//div[@class='_3I9_wc _2p6lqe']")
    _DISCOUNT_LABEL     = (By.XPATH, "//div[@class='_3Ay6Sb']")

    # Rating
    _RATING             = (By.XPATH, "//div[@class='_3LWZlK _1BLPMq'] | //div[@class='_3LWZlK']")
    _RATING_COUNT       = (By.XPATH, "//span[@class='_2_R_DZ']//span[1]")
    _REVIEW_COUNT       = (By.XPATH, "//span[@class='_2_R_DZ']//span[3]")

    # Add to cart / Buy
    _ADD_TO_CART_BTN    = (By.XPATH, "//button[@class='_2KpZ6l _2U9uOA IjkioY' and text()='Add to cart'] | //button[contains(text(),'Add to Cart')]")
    _BUY_NOW_BTN        = (By.XPATH, "//button[@class='_2KpZ6l _2U9uOA ihZ77e' and text()='Buy Now'] | //button[contains(text(),'Buy Now')]")

    # Wishlist
    _WISHLIST_BTN       = (By.XPATH, "//button[@class='_2KpZ6l _2U9uOA N_UKHl'] | //span[@class='_1s_Smc']")

    # Product images
    _MAIN_IMAGE         = (By.XPATH, "//img[@class='_396cs4 _2amPTt _3qGmMb' or contains(@class,'_3kidJX')]")
    _IMAGE_THUMBNAILS   = (By.XPATH, "//li[@class='_3nMexc _2r_T1I']//img | //ul[@class='_2Ck9a0']//li//img")

    # Product highlights
    _HIGHLIGHTS         = (By.XPATH, "//div[@class='_2418kt']//li | //ul[@class='_21Ahn-']//li")

    # Seller info
    _SELLER_NAME        = (By.XPATH, "//div[@id='sellerName']//span | //div[contains(@class,'_3B3hjH')]//span")

    # Offers
    _OFFERS_SECTION     = (By.XPATH, "//div[@class='_3xFhiH']")
    _OFFER_ITEMS        = (By.XPATH, "//ul[@class='CmqMRU']//li")

    # Pincode / delivery
    _PINCODE_INPUT      = (By.XPATH, "//input[@class='_3D57Ij' or contains(@placeholder,'pincode') or contains(@placeholder,'Pincode')]")
    _CHECK_DELIVERY_BTN = (By.XPATH, "//span[text()='Check']")
    _DELIVERY_INFO      = (By.XPATH, "//div[@class='_3XINqE']")

    # Reviews section
    _REVIEWS_HEADER     = (By.XPATH, "//div[contains(text(),'Ratings & Reviews')]")
    _REVIEW_ITEMS       = (By.XPATH, "//div[@class='_27M-vq']")

    # Specifications
    _SPECS_TABLE        = (By.XPATH, "//div[@class='_3k-BhJ']")

    # Breadcrumb
    _BREADCRUMBS        = (By.XPATH, "//div[@class='_1MR4o5']//a | //ol[@class='_2whKao']//a")

    # Out of stock
    _OUT_OF_STOCK       = (By.XPATH, "//div[contains(text(),'Out of Stock') or contains(@class,'_16FRp0')]")

    # ── Actions ───────────────────────────────────────────────────────────────

    def click_add_to_cart(self) -> "CartPage":
        from pages.cart_page import CartPage
        log.info("Clicking Add to Cart")
        self.scroll_to_top()
        self.click(self._ADD_TO_CART_BTN)
        self.pause(2.0)
        return CartPage(self.driver)

    def click_buy_now(self) -> "CartPage":
        from pages.cart_page import CartPage
        log.info("Clicking Buy Now")
        self.scroll_to_top()
        self.click(self._BUY_NOW_BTN)
        self.pause(2.0)
        return CartPage(self.driver)

    def click_wishlist(self) -> "ProductPage":
        log.info("Clicking Wishlist button")
        self.click(self._WISHLIST_BTN)
        self.pause(1.0)
        return self

    def check_delivery(self, pincode: str) -> str:
        """Enter a pincode and return the delivery info text."""
        log.info("Checking delivery for pincode: %s", pincode)
        self.type_text(self._PINCODE_INPUT, pincode)
        self.click(self._CHECK_DELIVERY_BTN)
        self.pause(1.5)
        try:
            return self.get_text(self._DELIVERY_INFO)
        except Exception:
            return ""

    def click_image_thumbnail(self, index: int = 0) -> "ProductPage":
        thumbnails = self.find_all(self._IMAGE_THUMBNAILS)
        if index < len(thumbnails):
            self.click_element(thumbnails[index])
        return self

    def scroll_to_reviews(self) -> "ProductPage":
        log.info("Scrolling to Reviews section")
        if self.element_exists(self._REVIEWS_HEADER):
            self.scroll_into_view(self._REVIEWS_HEADER)
            self.pause(1.0)
        return self

    def scroll_to_specs(self) -> "ProductPage":
        log.info("Scrolling to Specifications")
        if self.element_exists(self._SPECS_TABLE):
            self.scroll_into_view(self._SPECS_TABLE)
            self.pause(1.0)
        return self

    # ── Assertions / Getters ──────────────────────────────────────────────────

    def get_product_title(self) -> str:
        try:
            return self.get_text(self._PRODUCT_TITLE)
        except Exception:
            return self.get_title()

    def get_price(self) -> str:
        try:
            return self.get_text(self._PRICE)
        except Exception:
            return ""

    def get_original_price(self) -> str:
        try:
            return self.get_text(self._ORIGINAL_PRICE)
        except Exception:
            return ""

    def get_discount(self) -> str:
        try:
            return self.get_text(self._DISCOUNT_LABEL)
        except Exception:
            return ""

    def get_rating(self) -> str:
        try:
            return self.get_text(self._RATING)
        except Exception:
            return ""

    def get_highlights(self) -> list[str]:
        return self.get_all_texts(self._HIGHLIGHTS)

    def get_seller_name(self) -> str:
        try:
            return self.get_text(self._SELLER_NAME)
        except Exception:
            return ""

    def get_offer_count(self) -> int:
        return self.count_elements(self._OFFER_ITEMS)

    def is_add_to_cart_displayed(self) -> bool:
        return self.element_exists(self._ADD_TO_CART_BTN)

    def is_buy_now_displayed(self) -> bool:
        return self.element_exists(self._BUY_NOW_BTN)

    def is_product_page(self) -> bool:
        return "/p/" in self.get_current_url() or self.element_exists(self._PRODUCT_TITLE)

    def is_out_of_stock(self) -> bool:
        return self.element_exists(self._OUT_OF_STOCK)

    def is_main_image_displayed(self) -> bool:
        return self.element_exists(self._MAIN_IMAGE)

    def get_breadcrumbs(self) -> list[str]:
        return self.get_all_texts(self._BREADCRUMBS)

    def get_review_count(self) -> str:
        try:
            return self.get_text(self._REVIEW_COUNT)
        except Exception:
            return "0"
