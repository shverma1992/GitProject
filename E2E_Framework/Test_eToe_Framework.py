# Here we will see the End to End Framework Design using Pytest, Python and Selenium.
# To run tests parallely syntax: pytest -n 10 --> for 10 test scripts
# but you need to install "pytest-xdist" plugin.
import json
import pytest
#import os
#import sys

#sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from pageObjects import checkout_confirmation
from pageObjects.login import LoginPage
#from pageObjects.login import LoginPage
from pageObjects.shop import ShopPage

test_data_path = "C:\\Users\\shver\\PycharmProjects\\PythonTesting\\Data\\Test_eToe_Framework.json"
with open(test_data_path) as file:
    # load method will convert json file into Python object.
    test_data = json.load(file)
    test_list = test_data["data"]

@pytest.mark.smoke
@pytest.mark.parametrize("test_list_item",test_list)
def test_e2e(browserInstance,test_list_item):
    driver = browserInstance
    #driver.get("https://rahulshettyacademy.com/loginpagePractise/"
    #loginPage = LoginPage(driver)
    #loginPage.login(test_list_item["username"],test_list_item["password"])

    shop_page = ShopPage(driver)
    shop_page.add_product_to_cart(test_list_item["productName"])
    print(shop_page.getTitle())
    checkout_confirmation = shop_page.go_To_Cart()
    checkout_confirmation.checkout()
    checkout_confirmation.enter_delivery_address(test_list_item["country"])
    checkout_confirmation.validating_order()




