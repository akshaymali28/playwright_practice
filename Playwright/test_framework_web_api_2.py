import json

import pytest
from playwright.sync_api import Playwright

from Utils.apiBaseFramework import APIUtils
from pageObject.login import LoginPage


# json file -> util -> access into test
with open(r'Data/credentials.json') as f:
    test_data = json.load(f)
    print(test_data)
    user_cred_list = test_data['user_credentials']


@pytest.mark.parametrize('user_creds', user_cred_list)
def test_e2e_web_api_2(playwright:Playwright, browserInstance, user_creds ):
    email = user_creds["userEmail"]
    password = user_creds["userPassword"]


    #create order -> order id
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_creds)

    loginPage = LoginPage(browserInstance)
    loginPage.navigate()
    dashboardPage = loginPage.login(email, password)

    orderHistoryPage = dashboardPage.selectOrdersNavLink()

    orderDetailsPage = orderHistoryPage.selectOrders(orderId)
    orderDetailsPage.verifyOrderMessage()



# success with github




