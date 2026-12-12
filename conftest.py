import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        "--browser", action="store", default="chrome", help="Browser to run tests on"
    )


@pytest.fixture
def setup(request):
    global driver
    browser = request.config.getoption("--browser")
    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    elif browser == "edge":
        driver = webdriver.Edge()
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
