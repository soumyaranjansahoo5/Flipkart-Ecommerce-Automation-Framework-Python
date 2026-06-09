"""
test_cart.py – Test suite for Flipkart Shopping Cart.

Test IDs : TC_CART_001 → TC_CART_008
Covers   : Cart page load, empty state, place order button,
           price details, item removal, continue shopping.
"""

import allure
import pytest
from pages.cart_page import CartPage
from pages.home_page import HomePage


@allure.feature("Shopping Cart")
class TestCart:

    def _open_cart(self, driver) -> CartPage:
        """Helper: open cart page directly."""
        return CartPage(driver).open()

    # ── TC_CART_001 ───────────────────────────────────────────────────────────

    @allure.story("Cart Navigation")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.title("TC_CART_001 – Cart page loads via direct URL")
    def test_tc_cart_001_cart_page_loads(self, driver):
        with allure.step("Navigate to cart page directly"):
            cart = self._open_cart(driver)
        with allure.step("Verify URL contains 'viewcart' or 'cart'"):
            assert cart.is_cart_page(), \
                f"Expected cart URL; got: {cart.get_current_url()}"

    # ── TC_CART_002 ───────────────────────────────────────────────────────────

    @allure.story("Empty Cart")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC_CART_002 – Empty cart shows appropriate message or image")
    def test_tc_cart_002_empty_cart_state(self, driver):
        with allure.step("Open cart page (no items added)"):
            cart = self._open_cart(driver)
        with allure.step("Verify cart shows empty state or item list"):
            is_empty  = cart.is_cart_empty()
            has_items = cart.are_items_in_cart()
            assert is_empty or has_items, \
                "Cart page should show either empty state or items – neither found"

    # ── TC_CART_003 ───────────────────────────────────────────────────────────

    @allure.story("Cart Navigation")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_CART_003 – Cart icon in header navigates to cart page")
    def test_tc_cart_003_cart_icon_navigates(self, driver):
        with allure.step("Open home page and click cart icon"):
            home = HomePage(driver).open()
            cart = home.click_cart_icon()
        with allure.step("Verify cart page URL"):
            assert cart.is_cart_page(), \
                f"Expected cart URL after clicking icon; got: {cart.get_current_url()}"

    # ── TC_CART_004 ───────────────────────────────────────────────────────────

    @allure.story("Cart Content")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_CART_004 – Place Order button is visible when cart has items")
    def test_tc_cart_004_place_order_visible_with_items(self, driver):
        with allure.step("Open cart page"):
            cart = self._open_cart(driver)
        with allure.step("If cart has items, verify Place Order button"):
            if cart.are_items_in_cart():
                assert cart.is_place_order_displayed(), \
                    "Place Order button should be visible when cart has items"
            else:
                pytest.skip("Cart is empty – cannot test Place Order button")

    # ── TC_CART_005 ───────────────────────────────────────────────────────────

    @allure.story("Cart Content")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_CART_005 – Price details section is visible with items in cart")
    def test_tc_cart_005_price_details_visible(self, driver):
        with allure.step("Open cart page"):
            cart = self._open_cart(driver)
        with allure.step("If cart has items, verify price details section"):
            if cart.are_items_in_cart():
                assert cart.is_price_details_visible(), \
                    "Price details section should be visible when items are in cart"
            else:
                pytest.skip("Cart is empty – skipping price details check")

    # ── TC_CART_006 ───────────────────────────────────────────────────────────

    @allure.story("Cart Content")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_CART_006 – Cart item titles are non-empty strings")
    def test_tc_cart_006_item_titles_non_empty(self, driver):
        with allure.step("Open cart page"):
            cart = self._open_cart(driver)
        with allure.step("Validate item titles if items present"):
            if cart.are_items_in_cart():
                titles = cart.get_cart_item_titles()
                assert all(t.strip() for t in titles), \
                    "All cart item titles should be non-empty strings"
            else:
                pytest.skip("Cart is empty")

    # ── TC_CART_007 ───────────────────────────────────────────────────────────

    @allure.story("Cart Content")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_CART_007 – Cart item prices contain ₹ symbol")
    def test_tc_cart_007_item_prices_have_currency(self, driver):
        with allure.step("Open cart page"):
            cart = self._open_cart(driver)
        with allure.step("Validate prices contain ₹ symbol"):
            if cart.are_items_in_cart():
                prices = cart.get_cart_item_prices()
                assert any("₹" in p for p in prices), \
                    f"Cart prices should contain ₹; got: {prices}"
            else:
                pytest.skip("Cart is empty")

    # ── TC_CART_008 ───────────────────────────────────────────────────────────

    @allure.story("Cart Navigation")
    @allure.severity(allure.severity_level.MINOR)
    @allure.title("TC_CART_008 – Page title is non-empty on cart page")
    def test_tc_cart_008_cart_page_title(self, driver):
        with allure.step("Open cart page and get title"):
            cart = self._open_cart(driver)
            title = cart.get_title()
        with allure.step("Verify title is not blank"):
            assert title, f"Cart page title should not be blank; got: '{title}'"
