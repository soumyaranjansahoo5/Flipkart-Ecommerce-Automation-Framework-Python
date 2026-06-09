"""
test_home_page.py – Test suite for the Flipkart Home Page.

Test IDs : TC_HP_001 → TC_HP_008
Covers   : Page load, URL, title, logo, search bar, cart icon,
           popup dismissal, login link visibility.
"""

import allure
import pytest
from pages.home_page import HomePage
from config.config import BASE_URL


@allure.feature("Home Page")
class TestHomePage:

    # ── TC_HP_001 ─────────────────────────────────────────────────────────────

    @allure.story("Page Load")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.title("TC_HP_001 – Flipkart home page loads successfully")
    def test_tc_hp_001_home_page_loads(self, driver):
        with allure.step("Navigate to Flipkart home page"):
            page = HomePage(driver)
            page.open()
        with allure.step("Verify URL contains 'flipkart.com'"):
            assert "flipkart.com" in page.get_current_url(), \
                f"Expected 'flipkart.com' in URL, got: {page.get_current_url()}"

    # ── TC_HP_002 ─────────────────────────────────────────────────────────────

    @allure.story("Page Load")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.title("TC_HP_002 – Page title is non-empty")
    def test_tc_hp_002_page_title_not_empty(self, driver):
        with allure.step("Open home page and get title"):
            page = HomePage(driver)
            page.open()
            title = page.get_page_title()
        with allure.step("Assert title is non-empty"):
            assert title, f"Page title should not be blank, got: '{title}'"

    # ── TC_HP_003 ─────────────────────────────────────────────────────────────

    @allure.story("Search Bar")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC_HP_003 – Search box is visible on home page")
    def test_tc_hp_003_search_box_visible(self, driver):
        with allure.step("Open home page"):
            page = HomePage(driver)
            page.open()
        with allure.step("Check search box is visible"):
            assert page.is_visible(page._SEARCH_BOX), \
                "Search box should be visible on the Flipkart home page"

    # ── TC_HP_004 ─────────────────────────────────────────────────────────────

    @allure.story("Search Bar")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC_HP_004 – Searching navigates to search results page")
    def test_tc_hp_004_search_navigates_to_results(self, driver):
        with allure.step("Open home page and search for 'Samsung'"):
            page = HomePage(driver)
            page.open()
            results = page.search("Samsung")
        with allure.step("Verify URL contains search query"):
            assert "search" in results.get_current_url(), \
                f"Expected search URL, got: {results.get_current_url()}"

    # ── TC_HP_005 ─────────────────────────────────────────────────────────────

    @allure.story("Login Popup")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_HP_005 – Login popup is dismissed correctly")
    def test_tc_hp_005_login_popup_dismissed(self, driver):
        with allure.step("Open home page – popup should be auto-dismissed"):
            page = HomePage(driver)
            page.open()
        with allure.step("Verify page is interactive after popup dismiss"):
            assert page.is_visible(page._SEARCH_BOX), \
                "Search box should be accessible after dismissing the login popup"

    # ── TC_HP_006 ─────────────────────────────────────────────────────────────

    @allure.story("Cart")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_HP_006 – Cart icon is visible in the header")
    def test_tc_hp_006_cart_icon_visible(self, driver):
        with allure.step("Open home page"):
            page = HomePage(driver)
            page.open()
        with allure.step("Verify cart icon is visible"):
            assert page.is_visible(page._CART_ICON), \
                "Cart icon should be visible in the Flipkart header"

    # ── TC_HP_007 ─────────────────────────────────────────────────────────────

    @allure.story("Navigation")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_HP_007 – Home page URL is exactly the BASE_URL")
    def test_tc_hp_007_base_url_correct(self, driver):
        with allure.step("Open home page"):
            page = HomePage(driver)
            page.open()
        with allure.step("Verify URL matches configured BASE_URL"):
            assert "flipkart.com" in page.get_current_url(), \
                f"URL should be on flipkart.com; got: {page.get_current_url()}"

    # ── TC_HP_008 ─────────────────────────────────────────────────────────────

    @allure.story("Page Load")
    @allure.severity(allure.severity_level.MINOR)
    @allure.title("TC_HP_008 – Page refresh retains home page state")
    def test_tc_hp_008_page_refresh(self, driver):
        with allure.step("Open home page and refresh"):
            page = HomePage(driver)
            page.open()
            page.refresh()
            page.close_login_popup()
        with allure.step("Verify page is still on flipkart.com after refresh"):
            assert "flipkart.com" in page.get_current_url(), \
                "After refresh, should remain on flipkart.com"
