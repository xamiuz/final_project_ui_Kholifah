import os
import allure
import pytest
from playwright.sync_api import sync_playwright
from pages.home_page import HomePage
from pages.login_page import LoginPage
from data.user_data import VALID_USER

@pytest.fixture(scope="function")
def page():
    headless_mode = os.getenv("HEADLESS", "true").lower() == "true"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless_mode, slow_mo=200)
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()
        yield page
        context.close()
        browser.close()

@pytest.fixture(scope="function")
def logged_in_page(page):
    home_page = HomePage(page)
    home_page.navigate_home()
    home_page.click_login_link()
    login_page = LoginPage(page)
    login_page.login(VALID_USER["email"], VALID_USER["password"])
    return page

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page_fixture = item.funcargs.get("page") or item.funcargs.get("logged_in_page")
        if page_fixture:
            try:
                screenshot = page_fixture.screenshot()
                allure.attach(
                    screenshot,
                    name=f"failure_{item.name}",
                    attachment_type=allure.attachment_type.PNG
                )
            except Exception:
                pass
