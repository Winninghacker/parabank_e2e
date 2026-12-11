
import pytest
from playwright.sync_api import expect

from framework.web.pages.login_page import LoginPage
from test_data.ui.login_data import (
    valid_login_data,
    invalid_login_scenarios
)


def test_valid_login(browser_page):
    login_page = LoginPage(browser_page)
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


@pytest.mark.parametrize(
    "username, password",
    invalid_login_scenarios
)
def test_invalid_login(browser_page, username, password):
    login_page = LoginPage(browser_page)
    login_page.navigate()

    login_page.login(username, password)

    expect(login_page.error_heading).to_be_visible()
