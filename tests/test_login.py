import allure
from playwright.sync_api import expect
from pages.home_page import HomePage
from pages.login_page import LoginPage
from data.user_data import VALID_USER, INVALID_PASSWORD_USER, UNREGISTERED_USER

# ==============================================================================
# UI Automation - Login Feature
# Author: Kholifah Dwi Annurrahma
# ==============================================================================
__author__ = "Kholifah Dwi Annurrahma"

@allure.epic("Automation Exercise UI")
@allure.feature("Login Feature")
@allure.label("owner", "Kholifah Dwi Annurrahma")
class TestLogin:

    @allure.story("Positive Test - Login with valid credentials")
    @allure.title("Verify user successfully logs in with registered valid credentials")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_login_successful_with_valid_credentials(self, page):
        home_page = HomePage(page)
        login_page = LoginPage(page)

        with allure.step("1. Navigate to home page and verify visibility"):
            home_page.navigate_home()
            expect(home_page.page).to_have_title("Automation Exercise")

        with allure.step("2. Click 'Signup / Login' link"):
            home_page.click_login_link()
            expect(login_page.get_login_title_locator()).to_be_visible()

        with allure.step("3. Enter valid email and password, then click Login"):
            login_page.login(VALID_USER["email"], VALID_USER["password"])

        with allure.step("4. Verify 'Logged in as username' is displayed"):
            expect(home_page.get_logged_in_element()).to_be_visible()
            expect(home_page.get_logged_in_element()).to_contain_text(VALID_USER["name"])

    @allure.story("Negative Test - Login with invalid password")
    @allure.title("Verify error message when logging in with incorrect password")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_failed_with_invalid_password(self, page):
        home_page = HomePage(page)
        login_page = LoginPage(page)

        with allure.step("1. Navigate to login page"):
            home_page.navigate_home()
            home_page.click_login_link()

        with allure.step("2. Enter registered email with wrong password"):
            login_page.login(INVALID_PASSWORD_USER["email"], INVALID_PASSWORD_USER["password"])

        with allure.step("3. Verify error message 'Your email or password is incorrect!' is visible"):
            expect(login_page.get_error_message_locator()).to_be_visible()
            expect(login_page.get_error_message_locator()).to_contain_text("Your email or password is incorrect!")

    @allure.story("Negative Test - Login with unregistered email")
    @allure.title("Verify error message when logging in with unregistered email")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_failed_with_unregistered_email(self, page):
        home_page = HomePage(page)
        login_page = LoginPage(page)

        with allure.step("1. Navigate to login page"):
            home_page.navigate_home()
            home_page.click_login_link()

        with allure.step("2. Enter unregistered email and password"):
            login_page.login(UNREGISTERED_USER["email"], UNREGISTERED_USER["password"])

        with allure.step("3. Verify error message 'Your email or password is incorrect!' is displayed"):
            expect(login_page.get_error_message_locator()).to_be_visible()
            expect(login_page.get_error_message_locator()).to_contain_text("Your email or password is incorrect!")

    @allure.story("Negative Test - Login with empty fields")
    @allure.title("Verify HTML5 validation when clicking login with blank inputs")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_failed_with_empty_fields(self, page):
        home_page = HomePage(page)
        login_page = LoginPage(page)

        with allure.step("1. Navigate to login page"):
            home_page.navigate_home()
            home_page.click_login_link()

        with allure.step("2. Click login button without entering credentials"):
            login_page.click_login_button()

        with allure.step("3. Verify login form remains active"):
            expect(login_page.get_email_input()).to_be_visible()
            expect(login_page.get_login_title_locator()).to_be_visible()
