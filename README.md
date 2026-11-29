# PytestNeemo — UI Test Automation

A Python UI automation project for the [SauceDemo](https://www.saucedemo.com/) practice application.

The repository demonstrates browser testing with **Pytest**, **Playwright (Python)**, and the **Page Object Model (POM)**.

## Tech stack

- Python 3.12+
- Pytest
- Playwright for Python
- pytest-playwright

## Covered scenarios

| Area | Scenarios |
|---|---|
| Authentication | Successful login, invalid credentials, empty username, protected inventory page |
| Cart | Add a product, remove a product |
| Checkout | Complete a demo checkout |
| Session | Logout |

## Project structure

```text
saucedemo/
├── src/
│   └── pages/              # Page Object Model classes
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

On Windows PowerShell, activate the environment with:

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

Run tests by marker:

```bash
pytest -m smoke -v
pytest -m regression -v
```

## CI

GitHub Actions runs the UI suite on pushes to `main` and `qa/**` branches, on pull requests targeting `main`, and via manual dispatch.

The workflow installs Python dependencies and Chromium, executes Pytest, and uploads the JUnit XML report as a workflow artifact.

**Execution status:** the workflow has been configured, but test results are not claimed until a GitHub Actions run completes successfully.

## Test environment

All scenarios target the public SauceDemo practice application. The checkout flow is a demo flow and does not represent a real purchase. Do not replace the target URL with a production commerce site without reviewing the test side effects first.
