# Selenium Pytest Automation Framework
[![Selenium Pytest Tests](https://github.com/Nkereuwem03/selenium-pytest-framework/actions/workflows/selenium-tests.yml/badge.svg)](https://github.com/Nkereuwem03/selenium-pytest-framework/actions/workflows/selenium-tests.yml)

A hybrid UI test automation framework built with Python, Selenium WebDriver and pytest. The framework implements the Page Object Model (POM), data-driven testing, cross-browser execution, automated reporting and continuous integration with GitHub Actions and Jenkins.

The framework automates end-to-end shopping workflows on the GreenKart sample application.

## Key features

- **Page Object Model:** Reusable page classes that separate test logic from UI interactions.
- **Cross-browser testing:** Chrome, Firefox and Edge browser selection.
- **Data-driven testing:** Excel-based test data and configuration-driven product selection.
- **Test categorization:** Pytest markers for sanity and regression testing.
- **Parallel execution:** Multiple test workers using pytest-xdist.
- **Reporting:** HTML and Allure test reports.
- **Logging:** Centralized logging for test execution and troubleshooting.
- **Continuous integration:** GitHub Actions and Jenkins pipeline support.
- **Headless execution:** Browser automation in CI environments without a visible browser window.

## Technology stack

| Technology | Purpose |
| --- | --- |
| Python | Programming language |
| Selenium WebDriver | Browser automation |
| pytest | Test execution and fixtures |
| Page Object Model | Framework architecture |
| pytest-html | HTML test reporting |
| Allure | Interactive test reporting |
| pytest-xdist | Parallel test execution |
| GitHub Actions | Continuous integration |
| Jenkins | CI pipeline automation |
| Excel | Data-driven testing |

## Test coverage

The framework covers shopping workflows including:

- Home page validation
- Product selection and cart operations
- Checkout workflows
- Product quantity validation
- Data-driven checkout scenarios
- Sanity and regression tests

The data-driven checkout scenario validates the cart quantity, selects the country and accepts the terms before stopping short of order submission.

## Project structure

```
.
├── .github/
│   └── workflows/             # GitHub Actions workflows
├── configurations/
│   └── config.ini             # Application and test configuration
├── page_objects/
│   ├── home_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   └── order_confirmation_page.py
├── test_cases/
│   ├── test_home_page.py
│   ├── test_end_to_end_flow.py
│   └── test_end_to_end_flow_data_driven.py
├── test_data/
│   └── product_data.xlsx
├── utilities/
│   ├── custom_logger.py
│   ├── excel_utils.py
│   └── read_properties.py
├── Jenkinsfile
├── conftest.py
├── pytest.ini
├── requirements.txt
├── run.bat
└── ReadMe.md
```

## Getting started

### Prerequisites

- Python 3.10 or later
- Git
- Chrome, Firefox or Edge
- Internet access to the configured test application
- Java and Allure Commandline for generating Allure reports

### Clone the repository

```
git clone https://github.com/Nkereuwem03/selenium-pytest-framework.git
cd selenium-pytest-framework
```

### Linux and WSL setup

```
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Windows setup

```
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Selenium Manager can locate or obtain compatible browser drivers when required. The selected browser must be available in the execution environment.

## Running tests

### Run the complete test suite

```
python -m pytest -v
```

Chrome is the default browser.

### Select a browser

```
python -m pytest -v --browser chrome
python -m pytest -v --browser firefox
python -m pytest -v --browser edge
```

### Run a specific test file

```
python -m pytest -v test_cases/test_end_to_end_flow_data_driven.py
```

### Run sanity tests

```
python -m pytest -v -m sanity
```

### Run regression tests

```
python -m pytest -v -m regression
```

### Run multiple test categories

```
python -m pytest -v -m "sanity or regression"
```

### Run tests in parallel

```
python -m pytest -v -n 3
```

Adjust the worker count according to available system resources and test independence.

## Data-driven testing

The framework reads checkout test data from:

```
test_data/product_data.xlsx
```

The workbook uses the `Sheet1` worksheet with the following columns:

| product_name | quantity | country |
| --- | --- | --- |
| Cucumber | 5 | India |

Add a new row to introduce another checkout scenario.

The standard end-to-end test also reads its product list from the `test_data` section of `configurations/config.ini`.

## Test reporting

### HTML reports

```
mkdir -p reports
python -m pytest -v --html=reports/pytest-report.html --self-contained-html
```

Open `reports/pytest-report.html` in your browser to review the results.

### Allure reports

Generate test results:

```
python -m pytest -v --alluredir=allure-results
```

Generate and open the report:

```
allure generate allure-results --clean -o allure-report
allure open allure-report
```

Allure Commandline is a separate installation and requires Java. Ensure the `allure` command is available on your PATH.

## Continuous integration

### GitHub Actions

The repository includes a GitHub Actions workflow for automated browser testing.

The workflow generates browser-specific Allure results and reports for its matrix jobs and uploads them as workflow artifacts.

To review a run:

1. Open the repository's Actions tab.
2. Select the relevant workflow run.
3. Review the browser jobs and execution logs.
4. Download the available report artifacts.

### Jenkins

The repository includes a declarative `Jenkinsfile` for running the framework in Jenkins.

The pipeline performs the following stages:

1. **Checkout:** Retrieves the repository source code.
2. **Python Environment:** Creates a virtual environment and installs dependencies.
3. **Run Pytest:** Executes the test suite and generates a self-contained HTML report.
4. **Post-build:** Archives reports and logs the pipeline outcome.

#### Run the pipeline

1. Create a Pipeline job in Jenkins.
2. Configure Pipeline script from SCM.
3. Select Git and enter the repository URL.
4. Set the branch to `main`.
5. Set the script path to `Jenkinsfile`.
6. Save and select Build Now.

The Jenkins agent requires Python, virtual environment support, a compatible browser and access to the application under test.

## CI browser execution

The browser fixture enables headless execution when either `CI` or `GITHUB_ACTIONS` is set to `true`.

For a local Linux or WSL headless run:

```
CI=true python -m pytest -v
```

## Logging

Test execution logs are written to:

```
logs/test_log.log
```

Use the logs alongside test reports to investigate failures.

## Windows batch runner

The repository includes an optional Windows batch script:

```
.\run.bat
```

To select Firefox:

```
.\run.bat --browser firefox
```

## Configuration

Update `configurations/config.ini` to change the application URL, expected page title or configured product list.

Browser initialization and teardown are managed by the `setup` fixture in `conftest.py`.

## Author

Nkereuwem Udoudo

[GitHub](https://github.com/Nkereuwem03)
