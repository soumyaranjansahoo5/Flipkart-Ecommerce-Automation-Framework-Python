"""
test_search.py – Test suite for Flipkart Search functionality.

Test IDs : TC_SRCH_001 → TC_SRCH_010
Covers   : Search bar input, results page load, product count, sort options,
           partial keyword, special characters, empty search, pagination.
"""

import allure
import pytest
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage


@allure.feature("Search")
class TestSearch:

    # ── TC_SRCH_001 ───────────────────────────────────────────────────────────

    @allure.story("Basic Search")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.title("TC_SRCH_001 – Search for 'Samsung Galaxy' returns results")
    def test_tc_srch_001_search_returns_results(self, driver):
        with allure.step("Open home and search for 'Samsung Galaxy'"):
            page = HomePage(driver).open()
            results = page.search("Samsung Galaxy")
        with allure.step("Verify results page is displayed"):
            assert results.is_results_page(), "Should be on search results page"
        with allure.step("Verify at least one product is shown"):
            assert results.are_products_displayed(), \
                "Search should return at least one product"

    # ── TC_SRCH_002 ───────────────────────────────────────────────────────────

    @allure.story("Basic Search")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC_SRCH_002 – Search URL contains the search query")
    def test_tc_srch_002_search_url_contains_query(self, driver):
        with allure.step("Search for 'Dell Laptop'"):
            results = HomePage(driver).open().search("Dell Laptop")
        with allure.step("Verify URL contains 'Dell'"):
            assert "Dell" in results.get_current_url() or \
                   "dell" in results.get_current_url(), \
                f"URL should contain 'dell'; got: {results.get_current_url()}"

    # ── TC_SRCH_003 ───────────────────────────────────────────────────────────

    @allure.story("Basic Search")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC_SRCH_003 – Search results show multiple products")
    def test_tc_srch_003_multiple_products_returned(self, driver):
        with allure.step("Search for 'boAt earphones'"):
            results = HomePage(driver).open().search("boAt earphones")
        with allure.step("Verify product count is greater than 1"):
            count = results.get_product_count()
            assert count > 1, \
                f"Expected more than 1 product; got: {count}"

    # ── TC_SRCH_004 ───────────────────────────────────────────────────────────

    @allure.story("Sort")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_SRCH_004 – Sort bar is visible on search results page")
    def test_tc_srch_004_sort_bar_visible(self, driver):
        with allure.step("Search for 'Fastrack watch'"):
            results = HomePage(driver).open().search("Fastrack watch")
        with allure.step("Verify sort bar is rendered"):
            assert results.is_sort_bar_visible(), \
                "Sort bar should be visible on the search results page"

    # ── TC_SRCH_005 ───────────────────────────────────────────────────────────

    @allure.story("Sort")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_SRCH_005 – Sort by Price Low to High does not crash the page")
    def test_tc_srch_005_sort_price_low_to_high(self, driver):
        with allure.step("Search and sort by price low to high"):
            results = HomePage(driver).open().search("Samsung TV")
            results.sort_by_price_low_to_high()
        with allure.step("Verify still on results page after sorting"):
            assert results.is_results_page(), \
                "Should remain on search results page after sorting"
        with allure.step("Verify products still displayed"):
            assert results.are_products_displayed(), \
                "Products should still be visible after sorting"

    # ── TC_SRCH_006 ───────────────────────────────────────────────────────────

    @allure.story("Filter")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_SRCH_006 – Filter panel is visible on search results")
    def test_tc_srch_006_filter_panel_visible(self, driver):
        with allure.step("Search for 'laptop' and verify filter panel"):
            results = HomePage(driver).open().search("laptop")
        with allure.step("Assert filter panel is rendered"):
            assert results.is_filter_panel_visible(), \
                "Filter/refinement panel should be visible on search results"

    # ── TC_SRCH_007 ───────────────────────────────────────────────────────────

    @allure.story("Basic Search")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_SRCH_007 – Partial keyword search returns results")
    def test_tc_srch_007_partial_keyword_search(self, driver):
        with allure.step("Search with partial keyword 'Canon'"):
            results = HomePage(driver).open().search("Canon")
        with allure.step("Verify results are returned"):
            assert results.are_products_displayed(), \
                "Partial keyword 'Canon' should return at least one product"

    # ── TC_SRCH_008 ───────────────────────────────────────────────────────────

    @allure.story("Edge Cases")
    @allure.severity(allure.severity_level.MINOR)
    @allure.title("TC_SRCH_008 – Searching with numbers returns relevant results")
    def test_tc_srch_008_numeric_search(self, driver):
        with allure.step("Search for '55 inch TV'"):
            results = HomePage(driver).open().search("55 inch TV")
        with allure.step("Verify results page loaded"):
            assert results.is_results_page(), \
                "Numeric search term should navigate to results page"

    # ── TC_SRCH_009 ───────────────────────────────────────────────────────────

    @allure.story("Basic Search")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC_SRCH_009 – First product title is non-empty in results")
    def test_tc_srch_009_product_titles_non_empty(self, driver):
        with allure.step("Search for 'Redmi mobile'"):
            results = HomePage(driver).open().search("Redmi mobile")
        with allure.step("Get all product titles"):
            titles = results.get_product_titles()
        with allure.step("Verify at least one non-empty title"):
            assert any(t.strip() for t in titles), \
                "At least one product title should be non-empty"

    # ── TC_SRCH_010 ───────────────────────────────────────────────────────────

    @allure.story("Basic Search")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_SRCH_010 – Product prices are displayed in search results")
    def test_tc_srch_010_product_prices_displayed(self, driver):
        with allure.step("Search for 'headphones'"):
            results = HomePage(driver).open().search("headphones")
        with allure.step("Verify at least one price is visible"):
            prices = results.get_all_prices()
            assert len(prices) > 0, \
                "At least one product price should be visible in search results"
            assert any("₹" in p for p in prices), \
                "Prices should contain the ₹ currency symbol"
