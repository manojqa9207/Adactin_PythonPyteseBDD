from datetime import datetime
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Base URL for the application
BaseUrl = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
# Login credentials
UserName = "Admin"
Password = "admin123"

driver = None


@pytest.fixture(scope="class", autouse=True)
def browser_setup(request):

    chrome_option = Options()
    chrome_option.add_experimental_option("detach", True)

    # Create the Chrome service using the driver manager
    service = Service(ChromeDriverManager().install())

    # Initialize the driver
    request.cls.driver = webdriver.Chrome(service=service, options=chrome_option)
    request.cls.driver.maximize_window()
    request.cls.driver.get(BaseUrl)

    # Teardown after the test
    yield
    if request.cls.driver:
        request.cls.driver.quit()


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    today = datetime.now()
    report_dir = Path("hrmReports", today.strftime("%Y-%m-%d"))
    report_dir.mkdir(parents=True, exist_ok=True)
    report_path = report_dir / f"Report_{today.strftime('%Y%m%d_%H%M%S')}.html"
    config.option.htmlpath = str(report_path)
    config.option.self_contained_html = True


def pytest_html_report_title(report):
    report.title = "HRM Test Automation Report"
