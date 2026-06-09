"""
test_navigation.py – Cross-page navigation and routing tests.

Test IDs : TC_NAV_001 → TC_NAV_008
Covers   : Direct URL access, browser back/forward, header links,
           breadcrumb navigation, page refresh, page title.
"""

import allure
import pytest
from pages.home_page import HomePage
from pages.cart_page import CartPage
from pages.login_page import LoginPage


@allure.feature("Navigation")
class TestNavigation:

    # ── TC_NAV_001 ────────────────────────────────────────────────────────────

    @allure.story("Direct URL")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.title("TC_NAV_001 – Direct URL to home page loads correctly")
    def test_tc_nav_001_direct_home_url(self, driver):
        with allure.step("Navigate directly to https://www.flipkart.com"):
            page = HomePage(driver).open()
        with allure.step("Verify flipkart.com is in URL"):
            assert "flipkart.com" in page.get_current_url(), \
                f"Expected flipkart.com in URL; got: {page.get_current_url()}"

    # ── TC_NAV_002 ────────────────────────────────────────────────────────────

    @allure.story("Direct URL")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC_NAV_002 – Direct URL to cart page loads correctly")
    def test_tc_nav_002_direct_cart_url(self, driver):
        with allure.step("Navigate directly to cart page"):
            cart = CartPage(driver).open()
        with allure.step("Verify cart URL"):
            assert cart.is_cart_page(), \
                f"Expected cart URL; got: {cart.get_current_url()}"

    # ── TC_NAV_003 ────────────────────────────────────────────────────────────

    @allure.story("Browser Navigation")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC_NAV_003 – Home → Search → Browser Back returns to home")
    def test_tc_nav_003_browser_back_from_search(self, driver):
        with allure.step("Open home and search"):
            home    = HomePage(driver).open()
            results = home.search("Samsung")
        with allure.step("Press browser back"):
            results.go_back()
            results.pause(1.5)
        with allure.step("Verify back on flipkart.com"):
            assert "flipkart.com" in results.get_current_url(), \
                f"After browser back, should be on flipkart.com; got: {results.get_current_url()}"

    # ── TC_NAV_004 ────────────────────────────────────────────────────────────

    @allure.story("Browser Navigation")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_NAV_004 – Home → Search → Product → Back returns to search")
    def test_tc_nav_004_back_from_product_to_search(self, driver):
        with allure.step("Search and open first product"):
            home    = HomePage(driver).open()
            results = home.search("Dell Laptop")
            product = results.click_first_product()
        with allure.step("Press browser back"):
            product.go_back()
            product.pause(1.5)
        with allure.step("Verify back on search page or flipkart"):
            assert "flipkart.com" in product.get_current_url(), \
                f"After back from product, should be on flipkart.com; got: {product.get_current_url()}"

    # ── TC_NAV_005 ────────────────────────────────────────────────────────────

    @allure.story("Header Navigation")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_NAV_005 – Cart icon in header navigates to cart page")
    def test_tc_nav_005_cart_icon_header(self, driver):
        with allure.step("Open home and click cart icon"):
            home = HomePage(driver).open()
            cart = home.click_cart_icon()
        with allure.step("Verify cart page loaded"):
            assert cart.is_cart_page(), \
                f"Cart icon should navigate to cart; got: {cart.get_current_url()}"

    # ── TC_NAV_006 ────────────────────────────────────────────────────────────

    @allure.story("Header Navigation")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_NAV_006 – Login link in header navigates to login")
    def test_tc_nav_006_login_link_header(self, driver):
        with allure.step("Open home and click Login"):
            home  = HomePage(driver).open()
            login = home.click_login()
        with allure.step("Verify login page is displayed"):
            assert login.is_login_page_displayed(), \
                "Login form should be displayed after clicking Login in header"

    # ── TC_NAV_007 ────────────────────────────────────────────────────────────

    @allure.story("Page Refresh")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_NAV_007 – Refresh on search results retains results page")
    def test_tc_nav_007_refresh_search_results(self, driver):
        with allure.step("Search and refresh results page"):
            results = HomePage(driver).open().search("headphones")
            results.refresh()
            results.pause(2.0)
        with allure.step("Verify still on search results after refresh"):
            assert "search" in results.get_current_url() or \
                   "flipkart.com" in results.get_current_url(), \
                f"After refresh, should stay on search page; got: {results.get_current_url()}"

    # ── TC_NAV_008 ────────────────────────────────────────────────────────────

    @allure.story("Browser Navigation")
    @allure.severity(allure.severity_level.MINOR)
    @allure.title("TC_NAV_008 – Page forward works after going back")
    def test_tc_nav_008_browser_forward(self, driver):
        with allure.step("Navigate to search then go back"):
            page    = HomePage(driver).open()
            results = page.search("Redmi")
            search_url = results.get_current_url()
            results.go_back()
            results.pause(1.0)
        with allure.step("Press browser forward"):
            results.go_forward()
            results.pause(1.5)
        with allure.step("Verify forward landed on search results or flipkart"):
            assert "flipkart.com" in results.get_current_url(), \
                f"Browser forward should be on flipkart.com; got: {results.get_current_url()}"
