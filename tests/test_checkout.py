import re

import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage


@pytest.mark.smoke
def test_complete_end_to_end_purchase(
    inventory_page: InventoryPage, 
    cart_page: CartPage, 
    checkout_page: CheckoutPage
) -> None:
    """Test the complete end-to-end purchase flow."""
    # 1. Add two products ($29.99 + $9.99 = $39.98)
    inventory_page.add_item_to_cart("Sauce Labs Backpack")
    inventory_page.add_item_to_cart("Sauce Labs Bike Light")
    inventory_page.open_cart()
    
    # 2. Verify cart contents and proceed to checkout
    expect(cart_page.cart_items).to_have_count(2)
    expect(cart_page.item_names).to_have_text(
        ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
        )
    cart_page.proceed_to_checkout()
    
    # 3. Fill shipping info and verify calculated subtotal
    checkout_page.fill_customer_info("Vy", "Hoang", "12345")
    expect(checkout_page.subtotal_label).to_have_text("Item total: $39.98")
    subtotal, tax, total = checkout_page.get_order_amounts()
    assert round(subtotal + tax, 2) == total, (
        f"Expected subtotal ({subtotal}) + tax ({tax}) to equal total ({total})"
    )
    
    # 4. Complete order and verify confirmation screen
    checkout_page.finish_order()
    
    # Verify that the order confirmation page is displayed
    expect(checkout_page.page).to_have_url(re.compile(r".*/checkout-complete\.html$"))
    expect(checkout_page.complete_header).to_have_text("Thank you for your order!")


def test_checkout_requires_first_name(
        inventory_page: InventoryPage,
        cart_page: CartPage,
        checkout_page: CheckoutPage,
) -> None:
    # Add an item to the cart
    inventory_page.add_item_to_cart("Sauce Labs Backpack")
    inventory_page.open_cart()

    # Proceed to checkout
    cart_page.proceed_to_checkout()

    # Attempt to complete the order without filling the first name
    checkout_page.fill_customer_info("", "Hoang", "12345")

    # Verify that the first name field is required and error message is displayed
    expect(checkout_page.error_banner).to_be_visible()
    expect(checkout_page.error_banner).to_have_text("Error: First Name is required")
