
from playwright.sync_api import Playwright, expect

from Utils.apiBase import APIUtils


def test_e2e_web_api_1(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()


    #create order -> order id
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright)

    #login
    page.goto("https://rahulshettyacademy.com/client/#/auth/login")
    page.get_by_placeholder("email@example.com").fill("rahulshetty@gmail.com")
    page.locator("#userPassword").fill("Iamking@000")
    page.get_by_role("button", name="Login").click()

    #order history page -> order is present
    page.get_by_role("button", name="ORDERS").click()
    page.locator("tr").filter(has_text=orderId).get_by_role("button", name="View").click()
    expect(page.locator(".tagline")).to_contain_text("Thank you for Shopping With Us")
    context.close()
    browser.close()



