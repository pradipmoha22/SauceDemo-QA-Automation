
# SauceDemo QA Automation Framework

A Python-based web UI test automation project built using Playwright and Pytest. This project demonstrates functional testing of an e-commerce application using the Page Object Model (POM) design pattern.

## Project Overview

The framework automates important e-commerce workflows on the SauceDemo demo application, including:

- Login functionality
- Inventory verification
- Product sorting
- Shopping cart operations
- Checkout workflow

**Application:** https://www.saucedemo.com/

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Playwright | Browser automation |
| Pytest | Test execution framework |
| Page Object Model | Framework design pattern |
| pytest-html | HTML test reporting |
| Git & GitHub | Version control |

## Project Structure

```text
Project_1_Ecommerce/
│
├── pages/
│   ├── __init__.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   └── checkout_test.py
│
├── reports/
│
├── screenshots/
│
├── conftest.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Automated Test Scenarios

### 1. Login Testing

- Verify login with valid credentials.
- Verify login with invalid credentials.
- Verify locked-out user login behavior.

### 2. Inventory Testing

- Verify inventory page opens successfully.
- Verify product sorting by price (low to high).
- Verify product sorting by name (Z to A).

### 3. Shopping Cart Testing

- Verify product can be added to cart.
- Verify cart contains the selected product.
- Verify product can be removed from cart.

### 4. Checkout Testing

- Complete the checkout workflow.
- Verify successful order completion.

## Test Results

**Total automated tests: 10**

**Execution result: 10 passed**

The test suite covers login, inventory, cart and checkout workflows.

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- pip
- Git

### Step 1: Clone the repository

```bash
git clone https://github.com/pradipmoha22/SauceDemo-QA-Automation.git
```

### Step 2: Open the project directory

```bash
cd SauceDemo-QA-Automation
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Install Playwright browser

```bash
python -m playwright install chromium
```

## Run Automated Tests

Execute all tests:

```bash
python -m pytest -v
```

## Generate HTML Test Report

```bash
python -m pytest -v --html=reports/report.html --self-contained-html
```

Open `reports/report.html` in a browser to view the test results.

## Framework Features

- Page Object Model architecture
- Reusable page classes
- Pytest fixtures
- Assertions for test validation
- Automated browser interactions
- HTML test reporting
- Failure screenshot capture

## Skills Demonstrated

- Python programming
- Web UI automation
- Functional testing
- Test case implementation
- Pytest test execution
- Page Object Model
- Test reporting
- Git and GitHub

## Project Author

**Pradip Mohalkar**

- GitHub: https://github.com/pradipmoha22
- LinkedIn: https://linkedin.com/in/pradip-mohalkar-05211b198

---

*This is an independent QA automation portfolio project developed for practical learning and demonstration of software testing skills.*
