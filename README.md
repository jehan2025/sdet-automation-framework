# sdet-automation-framework

Automated tests for two public practice sites: the SauceDemo web app (Selenium) and the Restful-Booker API (requests), run with pytest.

## Project structure

- `pages/`: page objects, one class per web page
- `tests/ui/`: browser tests
- `tests/api/`: API tests
- `utils/`: shared helpers, including the Chrome driver factory
- `config/`: base URLs and test users
- `conftest.py`: shared fixtures and failure screenshots

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the tests

```bash
python -m pytest -v
```

Failed UI tests save a screenshot to `reports/screenshots/`. An HTML report is written to `reports/report.html`.

## CI

GitHub Actions runs the suite on every push to `main`. Chrome runs headless on CI, controlled by the `CI` environment variable.


## Test coverage

| File | What it covers |
|------|----------------|
| `tests/ui/test_smoke.py` | The SauceDemo site loads with the expected title |
| `tests/ui/test_login.py` | Valid login, locked-out user error, and empty username error |
| `tests/ui/test_cart.py` | Adding a backpack updates the cart badge, and the item appears in the cart |
| `tests/api/test_bookings.py` | Create, read, and missing-booking (404) requests on the Restful-Booker API |
