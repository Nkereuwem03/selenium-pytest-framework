import pytest
from selenium.webdriver.remote.webdriver import WebDriver

# from selenium.webdriver.support import expected_conditions
# from selenium.webdriver.support.ui import WebDriverWait
from page_objects.home_page import Home_Page
from utilities.read_properties import Read_Config


class Test_Home_Page:
    base_url = Read_Config.get_base_url()
    page_title = Read_Config.get_page_title()

    @pytest.mark.sanity
    @pytest.mark.regression
    def test_title(self, setup: WebDriver):
        setup.get(self.base_url)
        setup.maximize_window()

        home_page = Home_Page(setup)
        assert home_page.get_title() == self.page_title

    @pytest.mark.sanity
    def test_logo_displayed(self, setup: WebDriver):
        setup.get(self.base_url)
        setup.maximize_window()

        home_page = Home_Page(setup)
        assert home_page.is_logo_displayed() == True

    def test_cart_icon_displayed(self, setup: WebDriver):
        setup.get(self.base_url)
        setup.maximize_window()

        home_page = Home_Page(setup)
        assert home_page.is_cart_icon_displayed() == True
