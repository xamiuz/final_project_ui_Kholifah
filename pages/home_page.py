import allure
from pages.base_page import BasePage
from locators.home_locators import HomeLocators
from config.config import BASE_URL

class HomePage(BasePage):
    def __init__(self, page):
        super().__init__(page)

    @allure.step("Navigate to Home Page")
    def navigate_home(self):
        self.navigate(BASE_URL)

    @allure.step("Click 'Signup / Login' link in header")
    def click_login_link(self):
        self.page.locator(HomeLocators.LOGIN_LINK).click()

    @allure.step("Click 'Products' link in header")
    def click_products_link(self):
        self.page.locator(HomeLocators.PRODUCTS_LINK).click()

    @allure.step("Click 'Logout' link in header")
    def click_logout_link(self):
        self.page.locator(HomeLocators.LOGOUT_LINK).click()

    @allure.step("Check if 'Logged in as' is visible")
    def is_logged_in_visible(self) -> bool:
        return self.page.locator(HomeLocators.LOGGED_IN_AS).is_visible()

    @allure.step("Get 'Logged in as' username element")
    def get_logged_in_element(self):
        return self.page.locator(HomeLocators.LOGGED_IN_AS)

    @allure.step("Check if 'Logout' button is visible")
    def is_logout_visible(self) -> bool:
        return self.page.locator(HomeLocators.LOGOUT_LINK).is_visible()
