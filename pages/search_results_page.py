"""
search_results_page.py – Page Object for Flipkart Search Results.
URL: https://www.flipkart.com/search?q=<query>
"""

from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage
from utils.logger import get_logger

log = get_logger(__name__)


class SearchResultsPage(BasePage):
    """Page Object for Flipkart Search Results listing."""

    # ── Locators ──────────────────────────────────────────────────────────────

    # Product cards – Flipkart uses two grid layouts depending on category
    _PRODUCT_TITLES_GRID  = (By.XPATH, "//div[@class='_4rR01T' or @class='IRpwTa' or @class='s1Q9rs']")
    _PRODUCT_TITLES_LIST  = (By.XPATH, "//a[@class='IRpwTa' or @class='s1Q9rs' or @class='_4rR01T']")
    _PRODUCT_CARDS        = (By.XPATH, "//div[@class='_1AtVbE col-12-12'] | //div[contains(@class,'_2kHMtA')]")

    # First product link (most reliable selector)
    _FIRST_PRODUCT        = (By.XPATH, "(//div[@class='_1AtVbE col-12-12']//a[@class='_1fQZEK' or @class='s1Q9rs' or @class='IRpwTa' or @class='_2rpwqI'])[1]")
    _FIRST_PRODUCT_ALT    = (By.XPATH, "(//div[contains(@class,'_2kHMtA') or contains(@class,'_1xHGtK')]//a)[1]")

    # Prices
    _PRODUCT_PRICES       = (By.XPATH, "//div[@class='_30jeq3 _1_WHN1'] | //div[@class='_30jeq3']")
    _FIRST_PRICE          = (By.XPATH, "(//div[@class='_30jeq3 _1_WHN1'] | //div[@class='_30jeq3'])[1]")

    # Ratings
    _PRODUCT_RATINGS      = (By.XPATH, "//div[@class='_3LWZlK']")
    _FIRST_RATING         = (By.XPATH, "(//div[@class='_3LWZlK'])[1]")

    # Filters (left panel)
    _FILTER_SECTION       = (By.XPATH, "//div[@class='_1t9f3d' or contains(@class,'_1lCkBv')]")
    _SORT_RELEVANCE       = (By.XPATH, "//li[contains(@class,'_1hkmsj') and text()='Relevance']")
    _SORT_PRICE_LOW_HIGH  = (By.XPATH, "//li[contains(@class,'_1hkmsj') and contains(text(),'Price -- Low to High')]")
    _SORT_PRICE_HIGH_LOW  = (By.XPATH, "//li[contains(@class,'_1hkmsj') and contains(text(),'Price -- High to Low')]")
    _SORT_POPULARITY      = (By.XPATH, "//li[contains(@class,'_1hkmsj') and text()='Popularity']")
    _SORT_RATING          = (By.XPATH, "//li[contains(@class,'_1hkmsj') and text()='Rating']")
    _SORT_NEWEST          = (By.XPATH, "//li[contains(@class,'_1hkmsj') and text()='Newest First']")

    # Sort bar buttons
    _SORT_BAR             = (By.XPATH, "//div[@class='_1hkmsj' or contains(@class,'_2_R_DZ')]")

    # Pagination
    _NEXT_PAGE_BTN        = (By.XPATH, "//a[contains(@class,'_1LKTO3') and text()='Next']")
    _PREV_PAGE_BTN        = (By.XPATH, "//a[contains(@class,'_1LKTO3') and text()='Previous']")
    _PAGE_NUMBERS         = (By.XPATH, "//span[contains(@class,'_1G0WLw')]")

    # Search result header
    _RESULT_HEADER        = (By.XPATH, "//span[contains(text(),'results for') or contains(text(),'Showing results')]")
    _RESULT_COUNT         = (By.XPATH, "//span[@class='_2_R_DZ' or contains(@class,'_2_R_DZ')]")

    # No results
    _NO_RESULTS_MSG       = (By.XPATH, "//div[@class='_3O0U0u' or contains(@class,'_2Nmq_G')]")

    # Sponsored label
    _SPONSORED_LABELS     = (By.XPATH, "//div[contains(@class,'_1ZCTBM') or text()='Sponsored']")

    # Search box (to re-search from results page)
    _SEARCH_BOX           = (By.XPATH, "//input[@class='Pke_EE' or @name='q' or @title='Search for Products, Brands and More']")

    # ── Actions ───────────────────────────────────────────────────────────────

    def click_first_product(self) -> "ProductPage":
        """Click the first product in results and return ProductPage."""
        from pages.product_page import ProductPage
        log.info("Clicking first product in search results")
        for locator in [self._FIRST_PRODUCT, self._FIRST_PRODUCT_ALT]:
            try:
                if self.element_exists(locator):
                    self.click(locator)
                    self.pause(1.5)
                    return ProductPage(self.driver)
            except Exception:
                continue
        # Fallback: click any visible product title
        titles = self.driver.find_elements(By.XPATH,
            "//div[@class='_4rR01T'] | //a[@class='s1Q9rs'] | //a[@class='IRpwTa']")
        if titles:
            titles[0].click()
            self.pause(1.5)
        return ProductPage(self.driver)

    def sort_by_price_low_to_high(self) -> "SearchResultsPage":
        log.info("Sorting by Price – Low to High")
        self.click(self._SORT_PRICE_LOW_HIGH)
        self.pause(1.5)
        return self

    def sort_by_price_high_to_low(self) -> "SearchResultsPage":
        log.info("Sorting by Price – High to Low")
        self.click(self._SORT_PRICE_HIGH_LOW)
        self.pause(1.5)
        return self

    def sort_by_popularity(self) -> "SearchResultsPage":
        log.info("Sorting by Popularity")
        self.click(self._SORT_POPULARITY)
        self.pause(1.5)
        return self

    def sort_by_rating(self) -> "SearchResultsPage":
        log.info("Sorting by Rating")
        self.click(self._SORT_RATING)
        self.pause(1.5)
        return self

    def search_again(self, query: str) -> "SearchResultsPage":
        """Use the search box on the results page to search again."""
        log.info("Re-searching for: '%s'", query)
        self.type_text(self._SEARCH_BOX, query)
        self.press_enter(self._SEARCH_BOX)
        self.pause(2.0)
        return SearchResultsPage(self.driver)

    def go_to_next_page(self) -> "SearchResultsPage":
        log.info("Navigating to next results page")
        if self.element_exists(self._NEXT_PAGE_BTN):
            self.click(self._NEXT_PAGE_BTN)
            self.pause(2.0)
        return self

    def go_to_previous_page(self) -> "SearchResultsPage":
        log.info("Navigating to previous results page")
        if self.element_exists(self._PREV_PAGE_BTN):
            self.click(self._PREV_PAGE_BTN)
            self.pause(2.0)
        return self

    # ── Assertions / Getters ──────────────────────────────────────────────────

    def get_product_titles(self) -> list[str]:
        titles: list[str] = []
        for locator in [self._PRODUCT_TITLES_GRID, self._PRODUCT_TITLES_LIST]:
            titles = self.get_all_texts(locator)
            if titles:
                break
        log.debug("Found %d product titles", len(titles))
        return titles

    def get_product_count(self) -> int:
        for locator in [self._PRODUCT_TITLES_GRID, self._PRODUCT_TITLES_LIST]:
            count = self.count_elements(locator)
            if count > 0:
                return count
        return 0

    def get_first_product_price(self) -> str:
        try:
            return self.get_text(self._FIRST_PRICE)
        except Exception:
            return ""

    def get_all_prices(self) -> list[str]:
        return self.get_all_texts(self._PRODUCT_PRICES)

    def get_first_rating(self) -> str:
        try:
            return self.get_text(self._FIRST_RATING)
        except Exception:
            return ""

    def get_all_ratings(self) -> list[str]:
        return self.get_all_texts(self._PRODUCT_RATINGS)

    def is_results_page(self) -> bool:
        return "search" in self.get_current_url()

    def is_no_results_displayed(self) -> bool:
        return self.element_exists(self._NO_RESULTS_MSG)

    def are_products_displayed(self) -> bool:
        return self.get_product_count() > 0

    def is_next_page_available(self) -> bool:
        return self.element_exists(self._NEXT_PAGE_BTN)

    def is_filter_panel_visible(self) -> bool:
        return self.element_exists(self._FILTER_SECTION)

    def is_sort_bar_visible(self) -> bool:
        return self.element_exists(self._SORT_BAR)

    def get_search_query_from_url(self) -> str:
        url = self.get_current_url()
        if "q=" in url:
            return url.split("q=")[1].split("&")[0].replace("+", " ")
        return ""
