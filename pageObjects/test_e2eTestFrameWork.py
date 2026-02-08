import json

import pytest

from pageObjects.loginPage import LoginPage
from pageObjects.shopPage import ShopPage

test_data_path = './Data/test_e2eTestFramework.json'
with open(test_data_path) as f:
     test_data = json.load(f)
     test_list = test_data["data"]

@pytest.mark.smoke
@pytest.mark.parametrize("test_list_item",test_list)
def test_e2e(browserInstance,test_list_item):
    driver = browserInstance
    loginPage = LoginPage(driver)
    print(loginPage.getTitle())
    loginPage.login(test_list_item["userEmail"],test_list_item["userPassword"])
    shop_page = ShopPage(driver)
    print(shop_page.getTitle())
    shop_page.add_product_to_cart(test_list_item["productName"])
    checkout_confirmation = shop_page.goToCart()
    checkout_confirmation.checkout()
    print(checkout_confirmation.getTitle())
    checkout_confirmation.enter_delivery_address("India")
    checkout_confirmation.validate_order()