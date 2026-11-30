#  Invoking common Browser Instance for all Test files
# pytest -n 2 -m smoke --browser_name firefox --html=reports/report.html -- for the test cases to run

import pytest
from selenium import webdriver
import os
driver = None
# this code is standard when we use options
# when we didn't use "--browser_name chrome or firefox value in the command line"
# By default it will take --browser_name as "chrome" since default is chrome below
# Register Browser name
def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection")

@pytest.fixture(scope="function")
def browserInstance(request):
    global driver
    #setup
    # get option will automatically pass -- along with browser_name to pytest_addoption()
    browser_name = request.config.getoption("browser_name")
    if browser_name == "chrome":
        driver = webdriver.Chrome()

    elif browser_name == "firefox":
        driver = webdriver.Firefox()

    driver.implicitly_wait(5)
    driver.get("https://rahulshettyacademy.com/angularpractice/")
    #driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    driver.maximize_window()
    yield driver # Before test function execution
    #tear down
    driver.quit()  # Post your test function execution


# How to capture screenshots after test case execution in pytest.
# Screenshot of Pass or Failed Tests.

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    pytest_html = item.config.pluginmanager.getplugin("html")

    if pytest_html is None:
        return

    extra = getattr(report, "extras", [])

    if report.when == "call" and report.failed:

        # Get the driver belonging to this test
        driver = item.funcargs.get("browserInstance")

        if driver is not None:

            reports_dir = os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "reports"
            )

            os.makedirs(reports_dir, exist_ok=True)

            file_name = os.path.join(
                reports_dir,
                report.nodeid.replace("::", "_") + ".png"
            )

            print("Screenshot path:", file_name)

            # Save screenshot to the reports folder
            driver.save_screenshot(file_name)

            # Attach screenshot directly to HTML report
            screenshot = driver.get_screenshot_as_base64()

            extra.append(
                pytest_html.extras.image(
                    screenshot,
                    name="Failure Screenshot"
                )
            )

            print(
                "Screenshot saved:",
                os.path.exists(file_name)
            )

    report.extras = extra

def _capture_screenshot(file_name):
    driver.get_screenshot_as_file(file_name)
    print("Screenshot path:", file_name)



