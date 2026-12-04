import time

from playwright.sync_api import Playwright, expect

def test_UIChecks(playwright:Playwright):
    browser = playwright.chromium.launch(executable_path=r"C:\Users\akkid\AppData\Local\Google\Chrome\Application\chrome.exe", headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    #hide show textbox
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.locator("#hide-textbox").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()

    #Alert-boxes
    page.on("dialog", lambda dialog:dialog.accept())
    page.locator("#confirmbtn").click()

    #frame-handling
    pageFrame = page.frame_locator("courses-iframe")
    pageFrame.get_by_role("link", name = "All Access plan").click()
    expect(pageFrame.locator("body")).to_contain_text("Happy Subscibers")


    #identify price column
    #identify rice row
    #extract price of rice
def test_WebTableCheck(playwright:Playwright):
    browser = playwright.chromium.launch(executable_path=r"C:\Users\akkid\AppData\Local\Google\Chrome\Application\chrome.exe", headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    for index in range(page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="Price").count()>0:
            colValue = index
            print(f"Price column value is {colValue}")
            break

    riceRow = page.locator("tr").filter(has_text="Rice")
    rice_Price = riceRow.locator("td").nth(colValue).text_content()
    print(rice_Price)


def test_WebTableCheck1(playwright:Playwright):
    browser = playwright.chromium.launch(executable_path=r"C:\Users\akkid\AppData\Local\Google\Chrome\Application\chrome.exe", headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    headers = page.locator("thead th").all_text_contents()
    price_col_index = headers.index("Price")
    rice_row = page.locator("tr").filter(has_text="Rice")
    price = rice_row.locator("td").nth(price_col_index).text_content()
    print(price)
