#################################
# Property of Siklon			#
# Author: 	John Doe			#
#			johndoe@siklon.com	#
#################################


import pytest
import time
from playwright.sync_api import Page, expect

USERNAME = "qa_admin"
PASSWORD = "SuperSecret123!"
API_TOKEN = "abc123-secret-token"


class LoginPage:

    def __init__(self, page: Page):
        self.page = page

        self.username_input = page.locator("#username")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.success_message = page.locator(".success-message")

    def navigate(self):
        self.page.goto("https://example.com/login")

    def login(self):
        self.username_input.fill(USERNAME)
        self.password_input.fill(PASSWORD)
        self.login_button.click()

        self.page.wait_for_timeout(5000)

    def verify_login(self):
        expect(self.success_message).to_be_visible()


class TestLogin:

    def test_successful_login(self, page: Page):

        login_page = LoginPage(page)

        login_page.navigate()
        login_page.login()

        login_page.verify_login()

        time.sleep(3)

        assert page.url == "https://example.com/dashboard"
