
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class Selenium_Helper:
    def __init__(self, driver):
        self.driver = driver

    def webelement_enter(self, locator, value):
        WebDriverWait(self.driver,5).until(EC.visibility_of_element_located(locator)).send_keys(value)

    def webelement_click(self, locator):
        WebDriverWait(self.driver,5).until(EC.element_to_be_clickable(locator)).click()

    def get_title(self):
        return self.driver.title

    def get_current_url(self):
        return self.driver.current_url

    def navigate_to(self, url):
        self.driver.get(url)

    def refresh_page(self):
        self.driver.refresh()

    def go_back(self):
        self.driver.back()

    def go_forward(self):
        self.driver.forward()