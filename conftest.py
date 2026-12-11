import pytest
from playwright.sync_api import Page


@pytest.fixture(scope="function")
def browser_page(page: Page) -> Page:
    """Provide a fresh browser page for each test."""
    return page
