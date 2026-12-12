from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class Checkout_Page:
    country_dropdown_tag_name = "select"
    terms_checkbox_class = "chkAgree"
    
    def __init__(self, driver: WebDriver):
        self.driver = driver
        
    def select_country(self, country_name: str):
        country_dropdown = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                (By.TAG_NAME, self.country_dropdown_tag_name)
            )
        )
        for option in country_dropdown.find_elements(By.TAG_NAME, "option"):
            if option.text == country_name:
                option.click()
                break
        else:
            self.driver.save_screenshot("../screenshots/country_not_found.png")
            raise ValueError(f"Country not found: {country_name}")

    def accept_terms_and_conditions(self):
        terms_checkbox = self.driver.find_element(By.CLASS_NAME, self.terms_checkbox_class)
        if not terms_checkbox.is_selected():
            terms_checkbox.click()