# Page for Login
# By putting "*" at self.username_input, it will break the tuple into two parametrs or arguments.
# (*self.username_input) = (By.ID,"username")
from selenium.webdriver.common.by import By

from utils.browserutils import BrowserUtils


class LoginPage(BrowserUtils):

    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver
        self.username_input = (By.ID,"username")
        self.password = (By.NAME, "password")
        self.signIn_Btn = (By.ID, "signInBtn")




    def login(self,username,password):
        self.driver.find_element(*self.username_input).send_keys(username)
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.signIn_Btn).click()