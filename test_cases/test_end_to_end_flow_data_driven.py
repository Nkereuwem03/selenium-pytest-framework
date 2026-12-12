from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from page_objects.cart_page import Cart_Page
from page_objects.checkout_page import Checkout_Page
from page_objects.home_page import Home_Page
from utilities import excel_utils
from utilities.custom_logger import Log
from utilities.read_properties import Read_Config


class TestEndToEndFlowDataDriven:
    base_url = Read_Config.get_base_url()
    page_title = Read_Config.get_page_title()
    data_file = (
        Path(__file__).resolve().parents[1]
        / "test_data"
        / "product_data.xlsx"
    )
    data_sheet = "Sheet1"
    logger = Log.log_generator()

    def test_end_to_end_flow_data_driven(self, setup: WebDriver) -> None:
        test_data = excel_utils.read_data_as_dict_with_custom_headers(
            self.data_file,
            self.data_sheet,
            ["product_name", "quantity", "country"],
        )
        assert test_data, f"No test data found in {self.data_file}."

        setup.implicitly_wait(10)
        setup.maximize_window()
        home_page = Home_Page(setup)
        cart_page = Cart_Page(setup)
        checkout_page = Checkout_Page(setup)

        for row_number, row in enumerate(test_data, start=2):
            product_name = row["product_name"]
            raw_quantity = row["quantity"]
            country = row["country"]

            if not isinstance(product_name, str) or not product_name.strip():
                raise ValueError(
                    f"Missing product name in {self.data_sheet}, row {row_number}."
                )
            if isinstance(raw_quantity, bool):
                raise TypeError(
                    f"Invalid quantity in {self.data_sheet}, row {row_number}: "
                    f"{raw_quantity!r}."
                )
            try:
                numeric_quantity = float(raw_quantity)
            except (TypeError, ValueError) as error:
                raise TypeError(
                    f"Invalid quantity in {self.data_sheet}, row {row_number}: "
                    f"{raw_quantity!r}."
                ) from error
            if not numeric_quantity.is_integer() or numeric_quantity < 1:
                raise ValueError(
                    f"Quantity must be a positive whole number in "
                    f"{self.data_sheet}, row {row_number}: {raw_quantity!r}."
                )
            if not isinstance(country, str) or not country.strip():
                raise ValueError(
                    f"Missing country in {self.data_sheet}, row {row_number}."
                )

            quantity = int(numeric_quantity)
            product_name = product_name.strip()
            country = country.strip()

            self.logger.info(
                "Running data-driven checkout for product=%s, quantity=%s, country=%s",
                product_name,
                quantity,
                country,
            )

            # Start each spreadsheet row with an empty cart.
            setup.get(self.base_url)
            assert home_page.get_title() == self.page_title
            assert home_page.is_logo_displayed()
            assert home_page.is_cart_icon_displayed()

            home_page.click_product(
                [{"name": product_name, "quantity": quantity}]
            )
            home_page.click_cart_icon()
            home_page.click_proceed_to_checkout()

            cart_row = WebDriverWait(setup, 10).until(
                EC.visibility_of_element_located(
                    (
                        By.XPATH,
                        f"//table//tr[td[2]//p[contains(normalize-space(), '{product_name}')]]",
                    )
                )
            )
            quantity_cell = cart_row.find_element(By.XPATH, "./td[3]")
            assert quantity_cell.text == str(quantity)

            cart_page.click_place_order()
            checkout_page.select_country(country)
            checkout_page.accept_terms_and_conditions()
