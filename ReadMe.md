# Selenium with Python Hybrid Framework

A browser UI automation project built with Selenium WebDriver, pytest, and the
Page Object Model. The tests exercise the GreenKart sample application and
include both configuration-driven and Excel-driven test data.

## Features

- Chrome, Firefox, and Edge browser selection.
- Page objects for the home, cart, checkout, and order confirmation pages.
- Shared application settings in `configurations/config.ini`.
- Data-driven checkout scenarios from an Excel workbook.
- Pytest markers for selecting sanity and regression tests.
- HTML test reports and file-based test logging.

## Requirements

- Python 3.10 or later.
- A locally installed Chrome, Firefox, or Edge browser.
- Internet access to reach the application configured in
  `configurations/config.ini`.

Dependencies are listed in `requirements.txt`. Selenium 4 uses Selenium
Manager to locate or obtain a compatible browser driver when needed.

## Installation

Run these commands from the project root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell activation is restricted, use the virtual environment's Python
directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Running tests

Run the full suite with the default browser (Chrome):

```powershell
python -m pytest -v
```

Choose another supported browser with `--browser`:

```powershell
python -m pytest -v --browser firefox
python -m pytest -v --browser edge
```

Run a specific test file:

```powershell
python -m pytest -v test_cases\test_end_to_end_flow_data_driven.py
```

Create an HTML report:

```powershell
python -m pytest -s -v --html=reports\reports.html
```

The `--html` option is provided by `pytest-html`; the report is written to
`reports\reports.html`. The report's environment metadata is customized in
`conftest.py`.

### Allure report

Allure pytest integration is included in `requirements.txt`. Generate Allure
results and the HTML report with Allure Commandline:

```powershell
python -m pytest -v --alluredir=allure-results
allure generate allure-results --clean -o allure-report
allure open allure-report
```

Allure Commandline is separate from the Python packages and requires Java.
Install Allure Commandline, then ensure `allure` is on `PATH`. Generated
`allure-results` and `allure-report` directories are ignored by Git.

GitHub Actions also collects Allure results and generates a browser-specific
Allure HTML report for each matrix job. Both are included in the workflow
artifact for that browser.

### Markers

The `sanity` and `regression` markers are registered in `pytest.ini` and applied
to selected home-page tests.

```powershell
python -m pytest -v -m sanity
python -m pytest -v -m regression
python -m pytest -v -m "sanity or regression"
```

### Parallel execution

`pytest-xdist` is included in the dependencies. For example, run with three
workers:

```powershell
python -m pytest -v -n 3
```

Parallel runs open multiple browser sessions, so choose a worker count
appropriate for your machine and the target application.

### Optional Windows batch runner

Run tests from the project root with the batch file:

```powershell
.\run.bat
.\run.bat --browser firefox
```

The script activates `.venv` or `venv` if present, runs pytest, and writes the
HTML report to `reports\reports.html`. Additional pytest options can be passed
after the batch-file name.

## Test data and configuration

The data-driven checkout test reads `test_data\product_data.xlsx`, worksheet
`Sheet1`. Its columns, in order, are:

| `product_name` | `quantity` | `country` |
| --- | ---: | --- |
| Cucumber | 5 | India |

Add one row per scenario. Each row runs a checkout flow and verifies the
product quantity in the cart before selecting the country and accepting the
terms. The current test stops before submitting the order.

The standard end-to-end test reads its product list from the `test_data`
section of `configurations\config.ini`. Update that file to change the
application URL, expected page title, or configured product list.

## Project layout

```text
.
├── configurations/
│   └── config.ini
├── logs/
│   └── test_log.log
├── page_objects/
│   ├── cart_page.py
│   ├── checkout_page.py
│   ├── home_page.py
│   └── order_confirmation_page.py
├── reports/
├── test_cases/
│   ├── test_end_to_end_flow.py
│   ├── test_end_to_end_flow_data_driven.py
│   └── test_home_page.py
├── test_data/
│   └── product_data.xlsx
├── utilities/
│   ├── custom_logger.py
│   ├── excel_utils.py
│   └── read_properties.py
├── conftest.py
├── pytest.ini
├── requirements.txt
└── run.bat
```

Pytest logs are written to `logs\test_log.log`. Generated HTML reports are
written to the `reports` directory.