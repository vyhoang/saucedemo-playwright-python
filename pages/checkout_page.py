import re
from playwright.sync_api import Locator, Page

class CheckoutPage:
    """Page object covering SauceDemo checkout steps (info, overview, complete)."""
    def __init__(self, page: Page) -> None:
        self.page = page
        # Step 1: Customer Information
        self.first_name_input: Locator = page.get_by_test_id("firstName")
        self.last_name_input: Locator = page.get_by_test_id("lastName")
        self.postal_code_input: Locator = page.get_by_test_id("postalCode")
        self.continue_button: Locator = page.get_by_test_id("continue")
        self.error_banner: Locator = page.get_by_test_id("error")
        
        # Step 2: Overview
        self.subtotal_label: Locator = page.get_by_test_id("subtotal-label")
        self.finish_button: Locator = page.get_by_test_id("finish")
        self.tax_label: Locator = page.get_by_test_id("tax-label")
        self.total_label: Locator = page.get_by_test_id("total-label")

        
        # Step 3: Confirmation
        self.complete_header: Locator = page.get_by_test_id("complete-header")
  

    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        """Fill in the checkout information form."""
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()

    def finish_order(self) -> None:
        """Click the 'Finish' button to complete the order."""
        self.finish_button.click()

    def get_order_amounts(self) -> tuple[float, float, float]: 
        """Parse (subtotal, tax, total) floats from the overview labels.""" 
    
        def parse_amount(locator: Locator) -> float: 
            text = locator.inner_text() 
            match = re.search(r"\$([\d.]+)", text) 
            assert match is not None, f"Could not parse price from: {text}" 
            return float(match.group(1))

        return (
            parse_amount(self.subtotal_label),
            parse_amount(self.tax_label),
            parse_amount(self.total_label),
        )