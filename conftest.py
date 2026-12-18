import os

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page, Playwright

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

load_dotenv()  # Load environment variables from .env file


@pytest.fixture(scope="session", autouse=True)
def configure_test_id(playwright: Playwright) -> None:
    """
    Configure the test ID attribute for Playwright tests.

    This fixture sets the test ID attribute to "data-test-id" for all Playwright tests.
    It is automatically applied to all tests in the session.

    Args:
        playwright (Playwright): The Playwright instance.
    """
    playwright.selectors.set_test_id_attribute("data-test")


@ pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def inventory_page(login_page: LoginPage) -> InventoryPage:
    """Start tests already logged in on the Products page."""
    """
    Fixture to provide an InventoryPage object after logging in.

    Args:
        login_page (LoginPage): The LoginPage fixture.

    Returns:
        InventoryPage: An instance of the InventoryPage class.
    """
    username = os.getenv("SAUCE_USERNAME", "standard_user")
    password = os.getenv("SAUCE_PASSWORD", "secret_sauce")
    login_page.load()
    login_page.login(username, password)
    return InventoryPage(login_page.page)

@pytest.fixture
def cart_page(page: Page) -> CartPage:
    """Fixture to provide a CartPage object."""
    return CartPage(page)

@pytest.fixture
def checkout_page(page: Page) -> CheckoutPage:
    """Fixture to provide a CheckoutPage object."""
    return CheckoutPage(page)