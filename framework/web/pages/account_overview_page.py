from playwright.sync_api import Page


class AccountOverviewPage:

    def __init__(self, page: Page):
        self.page = page

        self.account_overview = page.get_by_role(
            "heading",
            name="Accounts Overview"
        )