from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class Order_Confirmation_Page:
    order_confirmation_message_class = "wrapperTwo"
    order_confirmation_message_xpath = "//div[@class='wrapperTwo']/h2"
    order_number_xpath = "//div[@class='order-number']"
    
    def __init__(self, driver: WebDriver):
        self.driver = driver

    def get_order_confirmation_message(self):
        return self.driver.find_element(By.XPATH, self.order_confirmation_message_xpath).text

    def get_order_number(self):
        order_number_element = self.driver.find_element(By.XPATH, self.order_number_xpath)
        order_number_text = order_number_element.text
        return order_number_text.split(":")[1].strip()