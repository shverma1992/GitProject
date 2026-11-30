
# It is a common method for all the pages.
# So the methods and variables in this parent class can be inherited by child pages.

class BrowserUtils:

    def __init__(self,driver):
        self.driver = driver


    def getTitle(self):

        return self.driver.title