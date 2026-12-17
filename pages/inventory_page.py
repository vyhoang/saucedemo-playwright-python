from playwright.sync_api import Locator, Page

class InventoryPage:
    """Page object for the SauceDemo inventory screen."""
    def __init__(self, page: Page) -> None:
        self.page = page
        self.title: Locator = page.get_by_test_id("title")
        self.sort_dropdown: Locator = page.get_by_test_id("product-sort-container")
        self.items: Locator = page.get_by_test_id("inventory-item")
        self.item_prices: Locator = page.get_by_test_id("inventory-item-price")
        self.cart_link: Locator = page.get_by_test_id("shopping-cart-link")
        self.cart_badge: Locator = page.get_by_test_id("shopping-cart-badge")
        self.menu_button: Locator = page.get_by_role("button", name="Open Menu")
        self.logout_link: Locator = page.get_by_test_id("logout-sidebar-link")

    def add_item_to_cart(self, item_name: str) -> None:
        """Add an item to the shopping cart by its name."""
        item_card = self.items.filter(has_text=item_name)
        item_card.get_by_role("button", name="Add to cart").click()

    def remove_item_from_cart(self, item_name: str) -> None:
        """Remove an item from the shopping cart by its name."""
        item_card = self.items.filter(has_text=item_name)
        item_card.get_by_role("button", name="Remove").click()

    def sort_by(self, value: str) -> None:
        """Sort products using dropdown values: 'az', 'za', 'lohi', 'hilo'."""
        self.sort_dropdown.select_option(value)

    def get_prices(self) -> list[float]:
        """Get a list of item prices as floats."""
        return [float(price.replace("$", "")) for price in self.item_prices.all_inner_texts()]

    def open_cart(self) -> None:
        """Open the shopping cart page."""
        self.cart_link.click()

    def logout(self) -> None:
        """Log out of the application."""
        self.menu_button.click()
        self.logout_link.click()