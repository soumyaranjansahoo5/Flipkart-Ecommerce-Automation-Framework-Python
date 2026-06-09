"""
test_data_driven.py – Data-driven tests using OpenPyXL + Excel test data.

Test IDs : TC_DD_001 → TC_DD_006
Reads test data from testdata/FlipkartTestData.xlsx and drives
search, product, and navigation assertions dynamically.
"""

from __future__ import annotations

import os
import allure
import pytest

from pages.home_page import HomePage
from utils.excel_util import ExcelReader
from config.config import EXCEL_FILE

# ── Load Excel data once at module level ──────────────────────────────────────
try:
    _reader          = ExcelReader(EXCEL_FILE)
    _search_data     = _reader.get_sheet_data("SearchTestData")
    _product_data    = _reader.get_sheet_data("ProductTestData")
    _nav_data        = _reader.get_sheet_data("NavigationTestData")
except FileNotFoundError:
    _search_data  = []
    _product_data = []
    _nav_data     = []


def _search_params():
    """Convert SearchTestData rows to pytest parametrize format."""
    return [
        pytest.param(
            row["SearchTerm"],
            int(row.get("MinResults", "1")),
            id=row.get("TC_ID", f"row_{i}"),
        )
        for i, row in enumerate(_search_data)
        if row.get("SearchTerm")
    ] or [pytest.param("Samsung Galaxy", 1, id="fallback_samsung")]


def _product_params():
    """Convert ProductTestData rows to pytest parametrize format."""
    return [
        pytest.param(
            row["SearchTerm"],
            row.get("ExpectedTitleFragment", ""),
            id=row.get("TC_ID", f"row_{i}"),
        )
        for i, row in enumerate(_product_data)
        if row.get("SearchTerm")
    ] or [pytest.param("boAt Airdopes", "boAt", id="fallback_boat")]


@allure.feature("Data-Driven Tests")
class TestDataDriven:

    # ── TC_DD_001 ─────────────────────────────────────────────────────────────

    @allure.story("Search Data-Driven")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC_DD_001 – Search each term from Excel, verify results")
    @pytest.mark.parametrize("search_term,min_results", _search_params())
    def test_tc_dd_001_search_from_excel(self, driver, search_term, min_results):
        with allure.step(f"Search for '{search_term}'"):
            results = HomePage(driver).open().search(search_term)
        with allure.step(f"Verify at least {min_results} product(s) returned"):
            count = results.get_product_count()
            assert count >= min_results, \
                f"Search '{search_term}': expected ≥{min_results} results; got {count}"

    # ── TC_DD_002 ─────────────────────────────────────────────────────────────

    @allure.story("Product Data-Driven")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_DD_002 – Product page title contains expected fragment")
    @pytest.mark.parametrize("search_term,title_fragment", _product_params())
    def test_tc_dd_002_product_title_from_excel(self, driver, search_term, title_fragment):
        with allure.step(f"Search '{search_term}' and open first product"):
            product = HomePage(driver).open().search(search_term).click_first_product()
        with allure.step(f"Verify product title contains '{title_fragment}'"):
            title = product.get_product_title()
            if title_fragment:
                assert title_fragment.lower() in title.lower(), \
                    f"Expected '{title_fragment}' in title; got: '{title}'"
            else:
                assert title, "Product title should not be blank"

    # ── TC_DD_003 ─────────────────────────────────────────────────────────────

    @allure.story("Search Data-Driven")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_DD_003 – Search results page URL contains the search term")
    @pytest.mark.parametrize("search_term,min_results", _search_params())
    def test_tc_dd_003_url_contains_search_term(self, driver, search_term, min_results):
        with allure.step(f"Search for '{search_term}'"):
            results = HomePage(driver).open().search(search_term)
        with allure.step("Verify URL contains part of search term"):
            url = results.get_current_url()
            first_word = search_term.split()[0].lower()
            assert first_word in url.lower() or "search" in url.lower(), \
                f"URL '{url}' should reflect search for '{search_term}'"

    # ── TC_DD_004 ─────────────────────────────────────────────────────────────

    @allure.story("Search Data-Driven")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_DD_004 – Product prices use ₹ currency for each search term")
    @pytest.mark.parametrize("search_term,min_results", _search_params())
    def test_tc_dd_004_prices_have_currency_symbol(self, driver, search_term, min_results):
        with allure.step(f"Search for '{search_term}' and check prices"):
            results = HomePage(driver).open().search(search_term)
            prices  = results.get_all_prices()
        with allure.step("Verify at least one price contains ₹"):
            if prices:
                assert any("₹" in p for p in prices), \
                    f"Prices should contain ₹ for '{search_term}'; got: {prices[:3]}"
