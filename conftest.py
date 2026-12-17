import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions


def pytest_addoption(parser):
    parser.addoption(
        "--browser", action="store", default="chrome", help="Browser to run tests on"
    )


@pytest.fixture
def setup(request):
    global driver
    browser = request.config.getoption("--browser")
    ci = os.getenv("GITHUB_ACTIONS") == "true" or os.getenv("CI") == "true"

    if browser == "chrome":
        options = ChromeOptions()
        if ci:
            options.add_argument("--headless=new")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
        driver = webdriver.Chrome(options=options)
    elif browser == "firefox":
        options = FirefoxOptions()
        if ci:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)
    elif browser == "edge":
        options = EdgeOptions()
        if ci:
            options.add_argument("--headless=new")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
        driver = webdriver.Edge(options=options)
    else:
        raise ValueError("Unsupported browser")

    yield driver
    driver.quit()


# # hooks for adding environment info to the HTML report
# def pytest_configure(config):
#     config.stash[metadata_key]["Project Name"] = "Selenium Pytest Automation Framework"
#     config.stash[metadata_key]["Module Name"] = "End-to-End Testing"
#     config.stash[metadata_key]["Tester"] = "Nkereuwem Udoudo"


# hook for deleting/modifying environment info from the HTML report
def pytest_metadata(metadata):
    metadata.pop("Python", None)
    metadata.pop("JAVA_HOME", None)
    metadata.pop("Plugins", None)
    metadata.pop("Packages", None)
    metadata.pop("Platform", None)
    metadata["Project Name"] = "Selenium Pytest Automation Framework"
    metadata["Module Name"] = "End-to-End Testing"
    metadata["Tester"] = "Nkereuwem Udoudo"
