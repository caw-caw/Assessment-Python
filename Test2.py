#################################
# Property of Siklon			#
# Author: 	John Doe			#
#			johndoe@siklon.com	#
#################################

import time
import pytest
from playwright.sync_api import Page, expect

BASE_URL = "https://example.com"


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator("#username")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error_message = page.locator(".error-message")

    def navigate(self):
        self.page.goto(f"{BASE_URL}/login")

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        time.sleep(5)


class DashboardPage:
    def __init__(self, page: Page):
        self.page = page
        self.welcome_banner = page.locator(".welcome-banner")
        self.menu_items = page.locator(".menu-item")
        self.logout_button = page.locator("#logout-button")

    def verify_welcome_message(self, expected_text: str):
        actual_text = self.welcome_banner.inner_text()
        if actual_text == expected_text:
            print("Welcome message is correct!")
        else:
            print("Welcome message is wrong!")

    def click_menu_item(self, item_name: str):
        for i in range(self.menu_items.count()):
            item = self.menu_items.nth(i)
            if item.inner_text() == item_name:
                item.click()
                break

    def logout(self):
        if self.logout_button.is_visible():
            self.logout_button.click()


class TestApp:
    def test_valid_login(self, page: Page):
        login_page = LoginPage(page)

        login_page.navigate()
        login_page.login("qa_user", "Password123!")

        assert page.url == f"{BASE_URL}/dashboard"
