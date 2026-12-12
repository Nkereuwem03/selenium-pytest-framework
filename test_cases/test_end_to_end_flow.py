from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from page_objects.cart_page import Cart_Page
from page_objects.checkout_page import Checkout_Page
from page_objects.home_page import Home_Page
from utilities.custom_logger import Log
from utilities.read_properties import Read_Config


class Test_End_To_End_Flow:
    base_url = Read_Config.get_base_url()
    page_title = Read_Config.get_page_title()
    product_list = Read_Config.get_product_list()
    logger = Log.log_generator()

    def test_end_to_end_flow(self, setup: WebDriver):
        self.logger.info("*****Starting end-to-end flow test*****")
        
        setup.get(self.base_url)
        setup.maximize_window()

        home_page = Home_Page(setup)
        cart_page = Cart_Page(setup)
        checkout_page = Checkout_Page(setup)

        assert home_page.get_title() == self.page_title
        assert home_page.is_logo_displayed()
        assert home_page.is_cart_icon_displayed()
        home_page.click_product(self.product_list)
        home_page.click_cart_icon()
        home_page.click_proceed_to_checkout()

        product_name = self.product_list[0]["name"]
        cart_row = WebDriverWait(setup, 10).until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    f"//table//tr[td[2]//p[contains(normalize-space(), '{product_name}')]]",
                )
            )
        )
        quantity_cell = cart_row.find_element(By.XPATH, "./td[3]")
        assert quantity_cell.text == str(self.product_list[0]["quantity"])

        cart_page.click_place_order()
        checkout_page.select_country("India")
        checkout_page.accept_terms_and_conditions()
