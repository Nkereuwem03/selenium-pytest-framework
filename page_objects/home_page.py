from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class Home_Page:
    # Locators
    logo_class_name = "greenLogo"
    cart_icon = "cart-icon"
    product_cards_css_selector = ".products .product"
    product_name_xpath = ".//h4"
    increase_quantity_button_xpath = ".//a[@class='increment']"
    decrease_quantity_button_xpath = ".//a[@class='decrement']"
    product_quantity_input_xpath = ".//input[@class='quantity']"
    add_to_cart_button_xpath = ".//button[contains(normalize-space(.),'ADD TO CART')]"
    proceed_to_checkout_button_xpath = "//button[normalize-space()='PROCEED TO CHECKOUT']"

    def __init__(self, driver: WebDriver):
        self.driver = driver

    def get_title(self):
        return self.driver.title

    def is_logo_displayed(self):
        return self.driver.find_element(
            By.CLASS_NAME, self.logo_class_name
        ).is_displayed()

    def is_cart_icon_displayed(self):
        return self.driver.find_element(By.CLASS_NAME, self.cart_icon).is_displayed()

    def click_cart_icon(self):
        self.driver.find_element(By.CLASS_NAME, self.cart_icon).click()

    def click_product(self, product_list: list[dict[str, str | int]]) -> None:
        products = self.driver.find_elements(
            By.CSS_SELECTOR, self.product_cards_css_selector
        )

        for requested_product in product_list:
            for product in products:
                product_name = product.find_element(
                    By.XPATH, self.product_name_xpath
                ).text
                if requested_product["name"] not in product_name:
                    continue

                quantity_input = product.find_element(
                    By.XPATH, self.product_quantity_input_xpath
                )
                current_quantity = int(quantity_input.get_attribute("value") or 0)
                desired_quantity = int(requested_product["quantity"])
                increase_button = product.find_element(
                    By.XPATH, self.increase_quantity_button_xpath
                )
                decrease_button = product.find_element(
                    By.XPATH, self.decrease_quantity_button_xpath
                )

                while current_quantity < desired_quantity:
                    increase_button.click()
                    current_quantity += 1
                while current_quantity > desired_quantity:
                    decrease_button.click()
                    current_quantity -= 1

                product.find_element(By.XPATH, self.add_to_cart_button_xpath).click()
                break
            else:
                raise ValueError(f"Product not found: {requested_product['name']}")

    def click_proceed_to_checkout(self):
        self.driver.find_element(
            By.XPATH, self.proceed_to_checkout_button_xpath
        ).click()