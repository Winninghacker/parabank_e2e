
import pytest
from playwright.sync_api import expect

from framework.web.pages.login_page import LoginPage
from framework.web.pages.open_new_account_page import OpenAccountPage
from test_data.ui.login_data import (
    valid_login_data,
    invalid_login_scenarios
)


def test_open_account(browser_page):
    login_page = LoginPage(browser_page)
    open_account_page = OpenAccountPage(browser_page)
    login_page.navigate()

    login_page.login(
        valid_login_data["username"],
        valid_login_data["password"]
    )

    expect(
        browser_page.get_by_role(
            "heading",
            name="Accounts Overview"
        )
    ).to_be_visible()

    open_account_page.navigate
    open_account_page.open_account