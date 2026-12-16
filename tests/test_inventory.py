from playwright.sync_api import expect

from pages.inventory_page import InventoryPage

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