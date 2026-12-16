from playwright.sync_api import Locator, Page

class CartPage:
    """Page object for the SauceDemo shopping cart screen."""
    def __init__(self, page: Page) -> None:
        self.page = page
        self.cart_items: Locator = page.get_by_test_id("inventory-item")
        self.item_names: Locator = page.get_by_test_id("inventory-item-name")
        self.checkout_button: Locator = page.get_by_test_id("checkout")
  

    def proceed_to_checkout(self) -> None:
        """Click the 'Checkout' button to proceed to the checkout process."""
        self.checkout_button.click()