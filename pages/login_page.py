import allure
from pages.base_page import BasePage
from locators.login_locators import LoginLocators
from config.config import LOGIN_URL

class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

    @allure.step("Navigate directly to Login Page")
    def navigate_to_login(self):
        self.navigate(LOGIN_URL)

    @allure.step("Fill login email: {email}")
    def fill_login_email(self, email: str):
        self.page.locator(LoginLocators.EMAIL_INPUT).fill(email)

    @allure.step("Fill login password")
    def fill_login_password(self, password: str):
        self.page.locator(LoginLocators.PASSWORD_INPUT).fill(password)

    @allure.step("Click 'Login' submit button")
    def click_login_button(self):
        self.page.locator(LoginLocators.LOGIN_BUTTON).click()

    @allure.step("Perform login action")
    def login(self, email: str, password: str):
        self.fill_login_email(email)
        self.fill_login_password(password)
        self.click_login_button()

    @allure.step("Get login error message locator")
    def get_error_message_locator(self):
        return self.page.locator(LoginLocators.ERROR_MESSAGE)

    @allure.step("Get login form title locator")
    def get_login_title_locator(self):
        return self.page.locator(LoginLocators.LOGIN_TITLE)

    @allure.step("Check if login form is displayed")
    def is_login_form_visible(self) -> bool:
        return self.page.locator(LoginLocators.LOGIN_TITLE).is_visible()

    def get_email_input(self):
        return self.page.locator(LoginLocators.EMAIL_INPUT)
