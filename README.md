# Flipkart E-Commerce Selenium Automation Framework

[![CI](https://github.com/soumyaranjansahoo5/Flipkart-Ecommerce-Selenium-Python-Framework/actions/workflows/ci.yml/badge.svg)](https://github.com/soumyaranjansahoo5/Flipkart-Ecommerce-Selenium-Python-Framework/actions)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![Selenium](https://img.shields.io/badge/Selenium-4.18.1-green)
![pytest](https://img.shields.io/badge/pytest-8.1.1-orange)
![Allure](https://img.shields.io/badge/Allure-2.13.5-blueviolet)

A **production-grade Python + Selenium 4 + pytest** automation framework for
[Flipkart](https://www.flipkart.com) — India's largest e-commerce platform.

Built with **Page Object Model (POM)**, **Allure Report**, **pytest-html**,
**OpenPyXL** data-driven testing, **Log4j2-style** rotating file logging,
**Jenkins** CI/CD pipeline, and full **GitHub Actions** integration.

---

## 📋 Table of Contents

- [Project Structure](#-project-structure)
- [Tech Stack](#-tech-stack)
- [Test Coverage](#-test-coverage)
- [Prerequisites](#-prerequisites)
- [Setup & Installation](#-setup--installation)
- [Configuration](#️-configuration)
- [Running Tests](#-running-tests)
- [Reports](#-reports)
- [Jenkins CI/CD](#-jenkins-cicd)
- [GitHub Actions](#-github-actions)
- [Framework Architecture](#-framework-architecture)
- [Author](#-author)

---

## 📁 Project Structure

```
Flipkart-Ecommerce-Selenium-Python-Framework/
│
├── .github/
│   └── workflows/
│       └── ci.yml                   # GitHub Actions pipeline
│
├── config/
│   ├── __init__.py
│   └── config.py                    # Central config (env-var overridable)
│
├── pages/                           # Page Object Model classes
│   ├── __init__.py
│   ├── base_page.py                 # Abstract parent – all Selenium actions
│   ├── home_page.py                 # Flipkart Home Page
│   ├── login_page.py                # Login / Authentication
│   ├── search_results_page.py       # Search results listing
│   ├── product_page.py              # Product detail page
│   ├── cart_page.py                 # Shopping cart
│   └── wishlist_page.py             # Wishlist
│
├── tests/                           # pytest test suites
│   ├── __init__.py
│   ├── test_home_page.py            # 8  Home page TCs
│   ├── test_search.py               # 10 Search TCs
│   ├── test_product_page.py         # 10 Product detail TCs
│   ├── test_cart.py                 # 8  Cart TCs
│   ├── test_login.py                # 8  Login TCs
│   ├── test_navigation.py           # 8  Navigation TCs
│   └── test_data_driven.py          # 4  Data-driven TCs (×N rows)
│
├── utils/
│   ├── __init__.py
│   ├── driver_factory.py            # Chrome/Firefox/Edge factory
│   ├── wait_util.py                 # Explicit / fluent wait helpers
│   ├── screenshot_util.py           # Screenshot capture on failure
│   ├── excel_util.py                # OpenPyXL Excel reader
│   └── logger.py                    # Rotating file + console logger
│
├── testdata/
│   └── FlipkartTestData.xlsx        # 5 sheets of Excel test data
│
├── reports/                         # Generated at runtime (git-ignored)
│   ├── flipkart_report.html         # pytest-html report
│   ├── allure-results/              # Allure raw results
│   └── screenshots/                 # Failure screenshots
│
├── logs/                            # Rolling log files (git-ignored)
│
├── conftest.py                      # pytest fixtures & hooks
├── pytest.ini                       # pytest configuration
├── setup.cfg                        # flake8/mypy/isort config
├── requirements.txt                 # Python dependencies
├── Jenkinsfile                      # Jenkins declarative pipeline
├── .env.example                     # Environment variable template
├── .gitignore
└── README.md
```

---

## 🛠 Tech Stack

| Technology       | Version  | Purpose                                        |
|------------------|----------|------------------------------------------------|
| Python           | 3.11     | Core language                                  |
| Selenium         | 4.18.1   | Browser automation                             |
| pytest           | 8.1.1    | Test framework & assertions                    |
| pytest-html      | 4.1.1    | Self-contained HTML test reports               |
| Allure           | 2.13.5   | Rich interactive HTML reports                  |
| WebDriverManager | 4.0.1    | Automatic ChromeDriver/GeckoDriver management  |
| OpenPyXL         | 3.1.2    | Excel data-driven test support                 |
| Faker            | 24.3.0   | Dynamic test data generation                   |
| python-dotenv    | 1.0.1    | Environment variable management via `.env`     |
| pytest-xdist     | 3.5.0    | Parallel test execution                        |
| pytest-rerunfailures | 14.0 | Automatic retry for flaky tests            |
| Jenkins          | –        | CI/CD declarative pipeline                     |
| GitHub Actions   | –        | Cloud CI with Allure GitHub Pages publishing   |

---

## ✅ Test Coverage

| Test File              | TCs   | Module Covered                                        |
|------------------------|-------|-------------------------------------------------------|
| `test_home_page.py`    | 8     | URL, title, search bar, cart icon, popup, refresh     |
| `test_search.py`       | 10    | Results, URL, count, sort, filter, partial, pagination|
| `test_product_page.py` | 10    | Title, price, rating, add-to-cart, image, breadcrumbs |
| `test_cart.py`         | 8     | Page load, empty state, items, price details, remove  |
| `test_login.py`        | 8     | Form fields, validation, navigation, Google login     |
| `test_navigation.py`   | 8     | Direct URL, back/forward, header links, refresh       |
| `test_data_driven.py`  | 4 × N | Search, product, URL, price – all Excel-driven        |
| **Total**              | **56+** | Across 6 modules                                    |

---

## 📦 Prerequisites

- **Python 3.11+** → [python.org](https://www.python.org/downloads/)
- **Google Chrome** (latest stable) → [google.com/chrome](https://www.google.com/chrome/)
- **Git**
- **Allure CLI** (for local report viewing) → `brew install allure` / [allure docs](https://docs.qameta.io/allure/)
- **Jenkins** (for CI pipeline) → [jenkins.io](https://www.jenkins.io/)

---

## 🚀 Setup & Installation

```bash
# 1. Clone the repository
git clone https://github.com/soumyaranjansahoo5/Flipkart-Ecommerce-Selenium-Python-Framework.git
cd Flipkart-Ecommerce-Selenium-Python-Framework

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # macOS / Linux
.venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment variables
cp .env.example .env
# Edit .env with your test credentials and settings
```

---

## ⚙️ Configuration

All settings live in `config/config.py` and can be overridden via `.env` or
environment variables — no source-file edits needed for CI:

```properties
# config/config.py defaults (overridable via .env or -D flags)
BASE_URL      = https://www.flipkart.com
BROWSER       = chrome          # chrome | firefox | edge
HEADLESS      = false
EXPLICIT_WAIT = 20
RETRY_COUNT   = 1
```

CI override example:
```bash
BROWSER=firefox HEADLESS=true python -m pytest tests/
```

---

## ▶️ Running Tests

### Run All Tests
```bash
python -m pytest
```

### Run Headless
```bash
HEADLESS=true python -m pytest
```

### Run a Specific Module
```bash
python -m pytest tests/test_search.py
python -m pytest tests/test_product_page.py
```

### Run by Marker
```bash
python -m pytest -m smoke
python -m pytest -m "search or product"
python -m pytest -m "not slow"
```

### Run with Different Browser
```bash
BROWSER=firefox python -m pytest
BROWSER=edge    python -m pytest
```

### Run in Parallel (4 workers)
```bash
python -m pytest -n 4
```

### Run a Specific Test
```bash
python -m pytest tests/test_search.py::TestSearch::test_tc_srch_001_search_returns_results
```

---

## 📊 Reports

### pytest-html Report
Auto-generated at `reports/flipkart_report.html` after every run.
Open in any browser:
```bash
open reports/flipkart_report.html
```

### Allure Report
```bash
# View results generated in the last run
allure serve reports/allure-results

# Generate static HTML report
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

---

## 🔧 Jenkins CI/CD

The `Jenkinsfile` defines a declarative pipeline with:

| Stage | Action |
|---|---|
| Checkout | Clone from Git |
| Setup Python | Create venv, install requirements |
| Prepare Dirs | Create reports/, logs/ directories |
| Run Tests | pytest with chosen suite & browser |
| Publish Allure | Allure Report Jenkins plugin |
| Archive Artifacts | HTML report, screenshots, logs |

**Jenkins setup:**
1. Install plugins: **Allure**, **HTML Publisher**, **AnsiColor**
2. Create a Pipeline job, point SCM to this repo
3. The `Jenkinsfile` is auto-detected
4. Build with parameters: browser, suite, headless

---

## 🔄 GitHub Actions

The workflow (`.github/workflows/ci.yml`) triggers on:

| Trigger | Action |
|---|---|
| Push to `main`/`develop` | Full test run |
| Pull Request to `main` | Full test run |
| Nightly 00:30 UTC | Full regression |
| Manual dispatch | Choose browser + suite |

Artifacts uploaded per run (15-day retention):
- pytest HTML report
- Allure raw results
- Failure screenshots
- Log files

Allure report auto-published to **GitHub Pages** on every `main` push.

---

## 🏛 Framework Architecture

```
tests/test_*.py
    │
    ├── conftest.py  (@pytest.fixture → driver lifecycle + screenshots)
    │
    └── pages/  (Page Object Model)
          ├── BasePage        ← all Selenium interactions
          ├── HomePage
          ├── LoginPage
          ├── SearchResultsPage
          ├── ProductPage
          ├── CartPage
          └── WishlistPage
                │
                └── utils/
                      ├── driver_factory.py   ← Chrome/Firefox/Edge init
                      ├── wait_util.py         ← Explicit / fluent waits
                      ├── screenshot_util.py   ← Capture on failure
                      ├── excel_util.py        ← OpenPyXL data reader
                      └── logger.py            ← Rotating file + console
```

**Key design decisions:**

| Decision | Reason |
|---|---|
| BasePage parent class | Zero code duplication across page objects |
| Explicit waits everywhere | No `time.sleep()` in production tests |
| `.env` + `config.py` | CI-friendly, no source edits for environment changes |
| `conftest.py` driver fixture | Function-scoped → fresh driver per test, no cross-test pollution |
| OpenPyXL ExcelReader | Reusable, sheet-agnostic data-driven parametrization |
| Allure + pytest-html | Both reports generated in one run for maximum visibility |

---

## 👤 Author

**Soumyaranjan Sahoo**  
Automation Test Engineer | Qatasys, Hyderabad  
📧 soumyaranjansahoo6530@gmail.com  
🔗 [LinkedIn](https://linkedin.com/in/soumyaranjansahoo7321) | [GitHub](https://github.com/soumyaranjansahoo5)

---

> **Application Under Test:** Flipkart → https://www.flipkart.com
# Flipkart-Ecommerce-Automation-Framework-Python
