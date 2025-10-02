# Test file for login feature
import pytest
from conftest import UserName, Password
from hrmPages.login_page import LoginPage
from selenium.webdriver.chrome.webdriver import WebDriver

@pytest.mark.usefixtures("browser_setup")
class Test_Login:
    driver: WebDriver

    def setup_class(self):
        self.loginpage = LoginPage(self.driver)

    def test_login(self):
        self.loginpage.login(UserName, Password)
