
from playwright.sync_api import Playwright


fakePayloadOrderResponse = {"Data":[],"message":"No Orders"}

#api call from browser -> api call contact server return back response to browser -> browser use response to generate html

def intercept_response(route):
    route.fulfill(
        json = fakePayloadOrderResponse
    )


def test_Network_1(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    #login
    page.goto("https://rahulshettyacademy.com/client/#/auth/login")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*", intercept_response)
    page.get_by_placeholder("email@example.com").fill("rahulshetty@gmail.com")
    page.locator("#userPassword").fill("Iamking@000")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="ORDERS").click()
    order_text = page.locator(".mt-4").text_content()
    print(order_text)
