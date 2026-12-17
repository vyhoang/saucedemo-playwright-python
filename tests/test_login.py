import re

import pytest
from playwright.sync_api import expect

from conftest import login_page
from pages.login_page import LoginPage

@pytest.mark.smoke
@pytest.mark.login
def test_valid_user_can_login(login_page: LoginPage) -> None:
    """Test that a valid user can log in successfully."""
    login_page.load()
    login_page.login("standard_user", "secret_sauce")
    
    expect(login_page.page).to_have_url(re.compile(r".*/inventory\.html$"))
    expect(login_page.page.get_by_test_id("title")).to_have_text("Products")


@pytest.mark.login
@pytest.mark.parametrize(
    ("username,password,error_message"), [
        (
            "locked_out_user", 
            "secret_sauce", 
            "Epic sadface: Sorry, this user has been locked out.",
        ),
        (
            "standard_user", 
            "wrong_password", 
            "Epic sadface: Username and password do not match any user in this service",
        ),
        (
            "", 
            "secret_sauce", 
            "Epic sadface: Username is required",
        ),
        (
            "standard_user", 
            "", 
            "Epic sadface: Password is required",
        ),
    ],
)
def test_invalid_login_shows_error(
    login_page: LoginPage, 
    username: str, 
    password: str, 
    error_message: str,
) -> None:
    """Test that invalid login attempts show the correct error message."""
    login_page.load()
    login_page.login(username, password)
    
    expect(login_page.error_banner).to_be_visible()

    
    expect(login_page.error_banner).to_have_text(error_message)


@pytest.mark.login
def test_unauthenticated_user_cannot_access_inventory(login_page: LoginPage) -> None:
    """Direct navigation to /inventory.html while logged out should redirect to login."""
    login_page.page.goto("/inventory.html")

    expect(login_page.page).to_have_url(re.compile(r"^https://www\.saucedemo\.com/?$"))
    expect(login_page.error_banner).to_be_visible()
    expect(login_page.error_banner).to_have_text(
        "Epic sadface: You can only access '/inventory.html' when you are logged in."
    )