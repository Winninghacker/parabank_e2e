
from playwright.sync_api import Page


class LoginPage:
    """Page Object representing the ParaBank login page."""

    def __init__(self, page: Page):
        self.page = page

        # Login form locators
        self.username_input = page.locator(
            "#loginPanel input[name='username']"
        )
        self.password_input = page.locator(
            "#loginPanel input[name='password']"
        )
        self.login_button = page.locator(
            "#loginPanel input[type='submit']"
        )

        # Navigation locator
        self.register_link = page.get_by_role(
            "link",
            name="Register"
        )

        # Error locator
        self.error_heading = page.get_by_role(
            "heading",
            name="Error!"
        )

    def navigate(self) -> None:
        """Navigate to the ParaBank login page."""
        self.page.goto(
            "https://parabank.parasoft.com/parabank/index.htm"
        )

    def login(self, username: str, password: str) -> None:
        """Authenticate using the supplied credentials."""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
