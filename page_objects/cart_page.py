from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class Cart_Page:
    cart_item_row_xpath = ".//tr[@class='cart-item']"
    product_name_xpath = ".//td[@class='product-name']"
    product_quantity_input_xpath = ".//input[@class='quantity']"
    product_price_xpath = ".//td[@class='product-price']"
    product_total_price_xpath = ".//td[@class='product-total-price']"
    place_order_button_xpath = "//button[normalize-space()='Place Order']"

    def __init__(self, driver: WebDriver):
        self.driver = driver

    def click_place_order(self):
        self.driver.find_element(By.XPATH, self.place_order_button_xpath).click()
