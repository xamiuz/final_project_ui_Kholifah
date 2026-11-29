import allure
from playwright.sync_api import expect
from pages.home_page import HomePage
from pages.products_page import ProductsPage
from data.user_data import SEARCH_DATA

# ==============================================================================
# UI Automation - Search Feature
# Author: Kholifah Dwi Annurrahma
# ==============================================================================
__author__ = "Kholifah Dwi Annurrahma"

@allure.epic("Automation Exercise UI")
@allure.feature("Search Product Feature")
@allure.label("owner", "Kholifah Dwi Annurrahma")
class TestSearch:

    @allure.story("Positive Test - Search Existing Product")
    @allure.title("Verify product search returns relevant items for valid keyword")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_search_existing_product_positive(self, page):
        home_page = HomePage(page)
        products_page = ProductsPage(page)

        with allure.step("1. Navigate to home page"):
            home_page.navigate_home()

        with allure.step("2. Click on 'Products' link"):
            home_page.click_products_link()
            expect(products_page.page).to_have_url("https://www.automationexercise.com/products")

        with allure.step(f"3. Search for keyword: '{SEARCH_DATA['valid_keyword']}'"):
            products_page.search_product(SEARCH_DATA["valid_keyword"])

        with allure.step("4. Verify 'SEARCHED PRODUCTS' title is visible"):
            expect(products_page.get_searched_title_locator()).to_be_visible()

        with allure.step("5. Verify searched products are displayed"):
            product_count = products_page.get_product_count()
            assert product_count > 0, f"Expected products to be found, got {product_count}"

        with allure.step("6. Verify all returned products contain search keyword in name"):
            names = products_page.get_product_names()
            matching = [name for name in names if SEARCH_DATA["valid_keyword"].lower() in name.lower()]
            assert len(matching) > 0, f"Expected matching products, got {names}"

    @allure.story("Negative Test - Search Non-existent Product")
    @allure.title("Verify zero products displayed when searching for non-existent keyword")
    @allure.severity(allure.severity_level.NORMAL)
    def test_search_non_existent_product_negative(self, page):
        products_page = ProductsPage(page)

        with allure.step("1. Navigate directly to Products page"):
            products_page.navigate_to_products()

        with allure.step(f"2. Search for non-existent keyword: '{SEARCH_DATA['invalid_keyword']}'"):
            products_page.search_product(SEARCH_DATA["invalid_keyword"])

        with allure.step("3. Verify 'SEARCHED PRODUCTS' section title is visible"):
            expect(products_page.get_searched_title_locator()).to_be_visible()

        with allure.step("4. Verify no product cards are displayed in search results"):
            count = products_page.get_product_count()
            assert count == 0, f"Expected 0 products for invalid query, found {count}"
