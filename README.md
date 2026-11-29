# PytestNeemo — UI Test Automation

A Python UI automation project for the [SauceDemo](https://www.saucedemo.com/) practice application.

The repository demonstrates browser testing with **Pytest**, **Playwright (Python)**, the **Page Object Model (POM)**, and **Allure Report**.

## Tech stack

- Python 3.12+
- Pytest
- Playwright for Python
- pytest-playwright
- Allure Pytest adapter

## Covered scenarios

| Area | Scenarios |
|---|---|
| Authentication | Successful login, invalid credentials, empty username, protected inventory page |
| Cart | Add a product, remove a product |
| Checkout | Complete a demo checkout |
| Session | Logout |

The current CI suite contains **8 UI tests** and runs in Chromium.

## Project structure

```text
saucedemo/
├── src/
│   └── pages/              # Page Object Model classes with Allure steps
└── tests/
    ├── login/              # Authentication and logout tests
    ├── cart/               # Cart scenarios
    ├── checkout/           # Checkout scenarios
    └── conftest.py         # Shared test fixtures
.github/
└── workflows/
    └── tests.yml           # GitHub Actions CI
pytest.ini
requirements.txt
```

## Setup

Create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
playwright install chromium
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

## Run tests

Run the complete UI suite:

```bash
pytest -v
```

Run a specific group:

```bash
pytest saucedemo/tests/login -v
pytest saucedemo/tests/cart -v
pytest saucedemo/tests/checkout -v
```

Run by marker:

```bash
pytest -m smoke -v
pytest -m regression -v
```

Generate Allure results locally:

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

## CI and reports

GitHub Actions runs the UI suite on pushes to `main` and `qa/**` branches, on pull requests targeting `main`, and via manual dispatch.

The workflow:
1. Installs Python dependencies, Java, and Chromium.
2. Executes the UI tests and produces JUnit and Allure results.
3. Generates a static Allure HTML report.
4. Uploads the JUnit file and HTML report as workflow artifacts.

The latest validated run completed **8 passed, 0 failed**. Reports are attached to each successful workflow run.

## Test environment

All scenarios target the public SauceDemo practice application. The checkout flow is a demo flow and does not represent a real purchase. Do not replace the target URL with a production commerce site without reviewing the test side effects first.
