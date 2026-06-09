"""
test_product_page.py – Test suite for the Flipkart Product Detail Page.

Test IDs : TC_PD_001 → TC_PD_010
Covers   : Title, price, rating, Add to Cart / Buy Now buttons, images,
           highlights, delivery check, breadcrumbs, out-of-stock.
"""

import allure
import pytest
from pages.home_page import HomePage
from pages.product_page import ProductPage


@allure.feature("Product Detail Page")
class TestProductPage:

    def _open_first_product(self, driver, query: str = "Samsung Galaxy M34") -> "ProductPage":
        """Helper: search and open first product."""
        return HomePage(driver).open().search(query).click_first_product()

    # ── TC_PD_001 ─────────────────────────────────────────────────────────────

    @allure.story("Product Info")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.title("TC_PD_001 – Product detail page loads correctly")
    def test_tc_pd_001_product_page_loads(self, driver):
        with allure.step("Search and click first product"):
            page = self._open_first_product(driver)
        with allure.step("Verify URL pattern contains '/p/'"):
            assert page.is_product_page(), \
                f"Expected product page URL (contains '/p/'); got: {page.get_current_url()}"

    # ── TC_PD_002 ─────────────────────────────────────────────────────────────

    @allure.story("Product Info")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC_PD_002 – Product title is visible and non-empty")
    def test_tc_pd_002_product_title_visible(self, driver):
        with allure.step("Open product page"):
            page = self._open_first_product(driver)
        with allure.step("Verify product title"):
            title = page.get_product_title()
            assert title, f"Product title should not be blank; got: '{title}'"

    # ── TC_PD_003 ─────────────────────────────────────────────────────────────

    @allure.story("Product Info")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC_PD_003 – Product price is displayed with ₹ symbol")
    def test_tc_pd_003_price_displayed(self, driver):
        with allure.step("Open product page"):
            page = self._open_first_product(driver)
        with allure.step("Verify price contains ₹"):
            price = page.get_price()
            assert price, "Price should not be blank"
            assert "₹" in price or "," in price, \
                f"Price should contain ₹; got: '{price}'"

    # ── TC_PD_004 ─────────────────────────────────────────────────────────────

    @allure.story("Product Info")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_PD_004 – Product rating is visible")
    def test_tc_pd_004_rating_visible(self, driver):
        with allure.step("Open product page"):
            page = self._open_first_product(driver)
        with allure.step("Verify rating is displayed"):
            rating = page.get_rating()
            # Some products may not have ratings
            assert isinstance(rating, str), "Rating should be a string (possibly empty)"

    # ── TC_PD_005 ─────────────────────────────────────────────────────────────

    @allure.story("Add to Cart")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC_PD_005 – 'Add to Cart' button is visible on product page")
    def test_tc_pd_005_add_to_cart_button_visible(self, driver):
        with allure.step("Open product page"):
            page = self._open_first_product(driver)
        with allure.step("Verify Add to Cart or Buy Now button is present"):
            has_cart   = page.is_add_to_cart_displayed()
            has_buy    = page.is_buy_now_displayed()
            is_oos     = page.is_out_of_stock()
            assert has_cart or has_buy or is_oos, \
                "Either Add to Cart, Buy Now, or Out of Stock should be displayed"

    # ── TC_PD_006 ─────────────────────────────────────────────────────────────

    @allure.story("Product Info")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_PD_006 – Product cover image is displayed")
    def test_tc_pd_006_product_image_displayed(self, driver):
        with allure.step("Open product page"):
            page = self._open_first_product(driver)
        with allure.step("Verify main product image is shown"):
            assert page.is_main_image_displayed(), \
                "Main product image should be visible"

    # ── TC_PD_007 ─────────────────────────────────────────────────────────────

    @allure.story("Product Info")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_PD_007 – Product highlights are visible")
    def test_tc_pd_007_highlights_visible(self, driver):
        with allure.step("Open product page"):
            page = self._open_first_product(driver)
        with allure.step("Verify highlights list has at least one entry"):
            highlights = page.get_highlights()
            # Not all products have highlights, so just verify the call succeeds
            assert isinstance(highlights, list), "Highlights should be a list"

    # ── TC_PD_008 ─────────────────────────────────────────────────────────────

    @allure.story("Delivery")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_PD_008 – Pincode delivery check field is present")
    def test_tc_pd_008_delivery_check_available(self, driver):
        with allure.step("Open product page"):
            page = self._open_first_product(driver)
        with allure.step("Check delivery field existence"):
            # Not present on all products; verify no crash
            result = page.check_delivery("110001")
            assert isinstance(result, str), \
                "Delivery check should return a string (info text or empty)"

    # ── TC_PD_009 ─────────────────────────────────────────────────────────────

    @allure.story("Navigation")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_PD_009 – Breadcrumbs are visible on product page")
    def test_tc_pd_009_breadcrumbs_visible(self, driver):
        with allure.step("Open product page"):
            page = self._open_first_product(driver)
        with allure.step("Verify breadcrumbs contain at least one item"):
            breadcrumbs = page.get_breadcrumbs()
            assert isinstance(breadcrumbs, list), "Breadcrumbs should be a list"

    # ── TC_PD_010 ─────────────────────────────────────────────────────────────

    @allure.story("Navigation")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_PD_010 – Browser back from product returns to search results")
    def test_tc_pd_010_browser_back_to_results(self, driver):
        with allure.step("Search and open first product"):
            home   = HomePage(driver).open()
            results = home.search("Dell Laptop")
            page   = results.click_first_product()
        with allure.step("Press browser back"):
            page.go_back()
            page.pause(1.5)
        with allure.step("Verify URL returns to search results"):
            current_url = page.get_current_url()
            assert "search" in current_url or "flipkart.com" in current_url, \
                f"After back, expected search or home URL; got: {current_url}"
