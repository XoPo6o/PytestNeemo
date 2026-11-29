from collections.abc import Iterator

import pytest
from playwright.sync_api import Page


@pytest.fixture
def set_up_tear_down(page: Page) -> Iterator[Page]:
    """Open the SauceDemo application and provide a fresh page per test."""
    page.goto("https://www.saucedemo.com/")
    yield page
