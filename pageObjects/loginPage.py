from selenium.webdriver.common.by import By
from pageObjects.shopPage import ShopPage
from utils.browserutils import BrowserUtils

class LoginPage(BrowserUtils):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver
        self.username_input = (By.ID, "username")
        self.password = (By.NAME, "password")
        self.sign_button = (By.ID, "signInBtn")

    def login(self,useremail,password):
        self.driver.find_element(*self.username_input).send_keys(useremail)
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.sign_button).click()
        """
        try:
            ok_button = WebDriverWait(self.driver, 10).until(
                expected_conditions.element_to_be_clickable((By.ID, "okayBtn"))
            )
            ok_button.click()
        except:
            pass  # modal may not appear sometimes
            """
        shop_page = ShopPage(self.driver)
        return shop_page