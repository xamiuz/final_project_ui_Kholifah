import allure
from playwright.sync_api import expect
from pages.home_page import HomePage
from pages.login_page import LoginPage
from locators.home_locators import HomeLocators

# ==============================================================================
# UI Automation - Logout Feature
# Author: Kholifah Dwi Annurrahma
# ==============================================================================
__author__ = "Kholifah Dwi Annurrahma"

@allure.epic("Automation Exercise UI")
@allure.feature("Logout Feature")
@allure.label("owner", "Kholifah Dwi Annurrahma")
class TestLogout:

    @allure.story("Positive Test - User Logout")
    @allure.title("Verify logged in user can successfully logout and return to login page")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_logout_successful_positive(self, logged_in_page):
        page = logged_in_page
        home_page = HomePage(page)
        login_page = LoginPage(page)

        with allure.step("1. Verify user is currently logged in"):
            expect(home_page.get_logged_in_element()).to_be_visible()

        with allure.step("2. Click 'Logout' link in header"):
            home_page.click_logout_link()

        with allure.step("3. Verify user is redirected to '/login' page"):
            expect(page).to_have_url("https://www.automationexercise.com/login")

        with allure.step("4. Verify 'Login to your account' form is visible"):
            expect(login_page.get_login_title_locator()).to_be_visible()

        with allure.step("5. Verify 'Logged in as' is no longer visible"):
            expect(page.locator(HomeLocators.LOGGED_IN_AS)).not_to_be_visible()

    @allure.story("Negative Test - Guest User Logout Link Availability")
    @allure.title("Verify guest user cannot see or access Logout button")
    @allure.severity(allure.severity_level.NORMAL)
    def test_unauthenticated_user_logout_button_not_visible_negative(self, page):
        home_page = HomePage(page)

        with allure.step("1. Navigate to Home Page as guest / unauthenticated"):
            home_page.navigate_home()

        with allure.step("2. Verify 'Logout' link is NOT present in header for guest"):
            expect(page.locator(HomeLocators.LOGOUT_LINK)).not_to_be_visible()

        with allure.step("3. Verify 'Signup / Login' link is visible"):
            expect(page.locator(HomeLocators.LOGIN_LINK)).to_be_visible()
