# Here we declare locators and events related to shop page


from selenium.webdriver.common.by import By

from pageObjects.checkout_confirmation import Checkout_Confirmation
from utils.browserutils import BrowserUtils


class ShopPage(BrowserUtils):

    def __init__(self,driver):
        # To activate driver from test to Parent class, we use super() method
        super().__init__(driver) #parent class constructor
        self.driver = driver
        self.shop_link = (By.CSS_SELECTOR, "a[href*='shop']")
        self.product_cards = (By.XPATH, "//div[@class='card h-100']")
        self.checkout_button = (By.CSS_SELECTOR, "a[class*='btn-primary']")


    def add_product_to_cart(self,product_name):

        # Creating locators with Regular Expressions
        # using CSS selector
        self.driver.find_element(*self.shop_link).click()
        self.driver.execute_script("window.scrollBy(0,document.body.scrollHeight)")
        # using Xpath
        # driver.find_element(By.XPATH, "//a[contains(@href,'shop')]").click()
        items = self.driver.find_elements(*self.product_cards)
        for item in items:
            productName = item.find_element(By.XPATH, "div/h4/a").text
            if productName == product_name:
                item.find_element(By.XPATH, "div/button").click()



    def go_To_Cart(self):
        self.driver.find_element(*self.checkout_button).click()
        checkout_confirmation = Checkout_Confirmation(self.driver)
        return checkout_confirmation



