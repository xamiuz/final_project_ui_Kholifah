import allure
from typing import List
from pages.base_page import BasePage
from locators.products_locators import ProductsLocators
from config.config import PRODUCTS_URL

class ProductsPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

    @allure.step("Navigate to Products Page")
    def navigate_to_products(self):
        self.navigate(PRODUCTS_URL)

    @allure.step("Search product with keyword: {keyword}")
    def search_product(self, keyword: str):
        self.page.locator(ProductsLocators.SEARCH_INPUT).fill(keyword)
        self.page.locator(ProductsLocators.SEARCH_BUTTON).click()

    @allure.step("Get 'Searched Products' title locator")
    def get_searched_title_locator(self):
        return self.page.locator(ProductsLocators.SEARCHED_TITLE)

    @allure.step("Get product cards count")
    def get_product_count(self) -> int:
        return self.page.locator(ProductsLocators.PRODUCT_CARDS).count()

    @allure.step("Get list of visible product names")
    def get_product_names(self) -> List[str]:
        return self.page.locator(ProductsLocators.PRODUCT_NAMES).all_inner_texts()
