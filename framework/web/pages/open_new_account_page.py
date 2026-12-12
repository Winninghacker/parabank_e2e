
from playwright.sync_api import Page


class OpenAccountPage:

    def __init__(self, page: Page):
        self.page = page

        # Navigation link
        self.open_new_account_link = page.get_by_role(
            "link",
            name="Open New Account"
        )

        # Account type dropdown
        self.account_type_dropdown = page.locator("#type")

        # Funding account dropdown
        self.from_account_dropdown = page.locator("#fromAccountId")

        # Open account button
        self.open_new_account_button = page.locator(
            "input[value='Open New Account']"
        )

        # Success message
        self.account_opened_heading = page.get_by_role(
            "heading",
            name="Account Opened!"
        )

    def navigate(self) -> None:
        self.open_new_account_link.click()

    def open_account(
        self,
        account_type: str,
        funding_account: str
    ) -> None:

        self.account_type_dropdown.select_option(label=account_type)

        self.from_account_dropdown.select_option(
            value=funding_account
        )

        self.open_new_account_button.click()
