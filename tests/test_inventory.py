import re
import pytest

from playwright.sync_api import expect


from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_inventory_displays_six_products(inventory_page: InventoryPage) -> None:
    """Test that the inventory page displays six products."""
    expect(inventory_page.title).to_have_text("Products")
    expect(inventory_page.items).to_have_count(6)

def test_add_and_remove_items_updates_cart_badge(inventory_page: InventoryPage) -> None:
    """Test that adding and removing items updates the cart badge correctly."""
    # Initially, the cart badge should not be visible
    expect(inventory_page.cart_badge).not_to_be_visible()

    # Add an item to the cart
    inventory_page.add_item_to_cart("Sauce Labs Backpack")
    expect(inventory_page.cart_badge).to_have_text("1")

    # Add another item to the cart
    inventory_page.add_item_to_cart("Sauce Labs Bike Light")
    expect(inventory_page.cart_badge).to_have_text("2")

    # Remove an item from the cart
    inventory_page.remove_item_from_cart("Sauce Labs Backpack")
    expect(inventory_page.cart_badge).to_have_text("1")

    # Remove the last item from the cart
    inventory_page.remove_item_from_cart("Sauce Labs Bike Light")
    expect(inventory_page.cart_badge).not_to_be_visible()

def test_sort_products_by_price_low_to_high(inventory_page: InventoryPage) -> None:
    """Test that sorting products by price from low to high works correctly."""
    inventory_page.sort_by("lohi")

    prices = inventory_page.get_prices()
    assert prices == sorted(prices), "Products are not sorted by price from low to high."

def test_cart_persists_after_page_reload(inventory_page: InventoryPage) -> None:
    """Test that items in the cart persist after a page reload."""
    # Add an item to the cart
    inventory_page.add_item_to_cart("Sauce Labs Backpack")
    inventory_page.add_item_to_cart("Sauce Labs Bike Light")
    expect(inventory_page.cart_badge).to_have_text("2")

    # Reload the page
    inventory_page.page.reload()

    # Verify that the cart badge still shows 2 items
    expect(inventory_page.cart_badge).to_have_text("2")

def test_user_can_logout(inventory_page: InventoryPage, login_page: LoginPage) -> None:
    """Logging out from the sidebar should return the user to the login screen."""
    inventory_page.logout()

    # Verify that the user is redirected to the login page
    expect(inventory_page.page).to_have_url(re.compile(r"^https://www\.saucedemo\.com/?$"))
    expect(login_page.login_button).to_be_visible()


@pytest.mark.xfail(
    strict=True,
    reason="Known SaucedDemo defect: product sorting is broken for problem user",    
)
def test_problem_user_sort_by_price_low_to_high(login_page: LoginPage) -> None:
    login_page.load()
    login_page.login("problem_user", "secret_sauce")

    inventory_page = InventoryPage(login_page.page)
    inventory_page.sort_by("lohi")

    prices = inventory_page.get_prices()
    assert prices == sorted(prices) 
    "Products are not sorted by price from low to high for problem user."