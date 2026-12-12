
from playwright.sync_api import expect

from framework.web.pages.login_page import LoginPage
from framework.web.pages.account_overview_page import AccountOverviewPage
from test_data.ui.login_data import valid_login_data


def test_account_overview(browser_page):

    # Step 1: Login
    login_page = LoginPage(browser_page)
    login_page.navigate()

    login_page.login(
        valid_login_data["username"],
        valid_login_data["password"]
    )

    # Step 2: Initialize Account Overview Page
    account_page = AccountOverviewPage(browser_page)

    # Step 3: Verify Accounts Overview page
    expect(account_page.account_overview).to_be_visible()
