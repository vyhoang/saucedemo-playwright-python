# SauceDemo E2E Test Automation (Playwright + Python)

[![Playwright Tests](https://github.com/vyhoang/saucedemo-playwright-python/actions/workflows/playwright.yml/badge.svg)](https://github.com/vyhoang/saucedemo-playwright-python/actions/workflows/playwright.yml)


End-to-end QA test automation suite for [SauceDemo](https://www.saucedemo.com/) built with **Python**, **Pytest**, and **Playwright** using the Page Object Model (POM) pattern.

## Test Coverage
- **Authentication (`tests/test_login.py`)**: Valid login + parametrized negative cases (locked-out user, wrong password, missing username/password).
- **Inventory & Cart (`tests/test_inventory.py`)**: Product count verification, price sorting (low to high), and dynamic cart badge updates.
- **Checkout (`tests/test_checkout.py`)**: Full multi-page purchase flow (inventory → cart → checkout info → subtotal verification → order confirmation) and required-field validation.

## Key Engineering Practices
- **Page Object Model**: Clean separation of locators/actions (`pages/`) and assertions (`tests/`).
- **Custom Test IDs**: Configured `data-test` globally via `playwright.selectors.set_test_id_attribute("data-test")` in `conftest.py`.
- **Fixture Composition**: Reusable `inventory_page` fixture handles authentication automatically for downstream tests.
- **CI/CD & Debugging**: GitHub Actions runs the full suite on every push/PR and uploads Playwright traces and screenshots on failure.

## Run Locally
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium

# Run full suite (headless)
pytest -v

# Run smoke tests in headed mode
pytest -m smoke --headed
```
