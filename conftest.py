"""
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service


def pytest_addoption(parser):
     parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection"
    )


@pytest.fixture(scope="function")
def browserInstance(request):
    global driver
    browser_name = request.config.getoption("browser_name")
    service_obj = Service()
    if browser_name == "chrome":
       driver = webdriver.Chrome(service=service_obj)
    elif browser_name == "firefox":
       driver = webdriver.Firefox(service=service_obj)

    options = webdriver.ChromeOptions()

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    }

    options.add_experimental_option("prefs", prefs)
    options.add_argument("--disable-features=PasswordLeakDetection")
    options.add_argument("--password-store=basic")

    driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(5)
    yield driver
    """
import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.firefox.service import Service as FirefoxService

driver = None

def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection"
    )


@pytest.fixture(scope="function")
def browserInstance(request):
    global driver
    browser_name = request.config.getoption("browser_name")

    if browser_name.lower() == "chrome":
        options = webdriver.ChromeOptions()

        # Disable ALL Google Chrome password manager + autofill popups
        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "autofill.profile_enabled": False,
            "autofill.password_enabled": False,
            "profile.default_content_setting_values.notifications": 2
        }
        options.add_experimental_option("prefs", prefs)

        # Disable Chrome password leak detection popup
        options.add_argument("--incognito")
        options.add_argument("--guest")
        """
        options.add_argument("--disable-features=PasswordLeakDetection")
        options.add_argument("--disable-features=PasswordManagerEnabled")
        options.add_argument("--disable-save-password-bubble")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-popup-blocking")
        options.add_argument("--password-store=basic")
   """
        driver = webdriver.Chrome(service=Service(), options=options)

    elif browser_name.lower() == "firefox":
        driver = webdriver.Firefox(service=FirefoxService())

    else:
        raise ValueError("Unsupported browser! Use chrome or firefox.")

    driver.implicitly_wait(5)
    driver.maximize_window()
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    yield driver

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
        """
            Extends the PyTest Plugin to take and embed screenshot in html report, whenever test fails.
            :param item:
            """
        pytest_html = item.config.pluginmanager.getplugin('html')
        outcome = yield
        report = outcome.get_result()
        extra = getattr(report, 'extra', [])

        if report.when == 'call' or report.when == "setup":
            xfail = hasattr(report, 'wasxfail')
            if (report.skipped and xfail) or (report.failed and not xfail):
                reports_dir = os.path.join(os.path.dirname(__file__), 'reports')
                file_name = os.path.join(reports_dir, report.nodeid.replace("::", "_") + ".png")
                print("file name is " + file_name)
                _capture_screenshot(file_name)
                if file_name:
                    html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                           'onclick="window.open(this.src)" align="right"/></div>' % file_name
                    extra.append(pytest_html.extras.html(html))
            report.extras = extra

def _capture_screenshot(file_name):
    driver.get_screenshot_as_file(file_name)