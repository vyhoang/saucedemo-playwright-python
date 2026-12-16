from playwright.sync_api import Locator, Page

class LoginPage:
    """Page object for the SauceDemo login screen."""
    def __init__(self, page: Page) -> None:
        self.page = page
        self.username_input: Locator = page.get_by_test_id("username")
        self.password_input: Locator = page.get_by_test_id("password")
        self.login_button: Locator = page.get_by_test_id("login-button")
        self.error_banner: Locator = page.get_by_test_id("error")

    def load(self) -> "LoginPage":
        """Load the login page."""
        self.page.goto("/")
        return self
    def login(self, username: str, password: str) -> None:
        """Perform login with the provided username and password."""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()