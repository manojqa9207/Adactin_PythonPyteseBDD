# Login page object model
from selenium.webdriver.common.by import By
from hrmHelpes.selenium_Helper import Selenium_Helper

class LoginPage(Selenium_Helper):
    # Page locators
    email = (By.XPATH, "//input[@name='username']")
    password = (By.XPATH, "//input[@type='password']")
    loginbtn = (By.XPATH, "//button[@type='submit']")

    def __init__(self, driver):
        super().__init__(driver)

    def login(self, username, pwd):
        self.webelement_enter(self.email, username)
        self.webelement_enter(self.password, pwd)
        self.webelement_click(self.loginbtn)
