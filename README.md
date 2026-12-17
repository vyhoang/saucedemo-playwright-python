# SauceDemo E2E Test Automation (Playwright + Python)

[![Playwright Tests](https://github.com/vyhoang/saucedemo-playwright-python/actions/workflows/playwright.yml/badge.svg)](https://github.com/vyhoang/saucedemo-playwright-python/actions/workflows/playwright.yml)


End-to-end QA test automation suite for [SauceDemo](https://www.saucedemo.com/) built with **Python**, **Pytest**, and **Playwright** using the Page Object Model (POM) pattern.

## Test Coverage

### Authentication & Access Control (`tests/test_login.py`)
- Valid login with `standard_user`
- Parametrized negative login cases (`locked_out_user`, wrong password, missing username, missing password)
- Unauthenticated route guard (`/inventory.html` redirects to login with error message)

### Inventory, Cart & Session (`tests/test_inventory.py`)
- Product catalog displays all 6 items
- Product sorting by price (low to high)
- Dynamic cart badge updates when adding and removing items
- Cart state persists across page reload
- Logout flow from the sidebar menu
- Known defect tracking for broken `problem_user` sorting (`@pytest.mark.xfail(strict=True)`)

### Checkout (`tests/test_checkout.py`)
- Full end-to-end purchase flow (inventory → cart → customer info → order confirmation)
- Dynamic order math verification (`subtotal + tax == total`)
- Checkout form validation (missing first name)


## Key Engineering Practices
- **Page Object Model**: Clean separation of locators/actions (`pages/`) and assertions (`tests/`).
- **Custom Test IDs**: Configured `data-test` globally via `playwright.selectors.set_test_id_attribute("data-test")` in `conftest.py`.
- **Fixture Composition**: Reusable `inventory_page` fixture handles authentication automatically for downstream tests.
- **Defect Tracking in CI**: Uses (`@pytest.mark.xfail(strict=True)`) so known app bugs stay documented without breaking CI--and automatically alert when fixed.
- **CI/CD & Debugging**: GitHub Actions runs the full suite on every push and Pull Request, uploading Playwright traces and screenshots on failure.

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
