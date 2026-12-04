
from playwright.sync_api import Playwright, expect

def test_UIValidationScript(playwright:Playwright):
    browser = playwright.chromium.launch(executable_path=r"C:\Users\akkid\AppData\Local\Google\Chrome\Application\chrome.exe", headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign In").click()
    iphoneProduct = page.locator("app-card").filter(has_text="iphone X")
    iphoneProduct.get_by_role("button").click()
    nokiaProduct = page.locator("app-card").filter(has_text="Nokia Edge")
    nokiaProduct.get_by_role("button").click()
    page.get_by_text("Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)


def test_childWindowScript(playwright:Playwright):
    browser = playwright.chromium.launch(executable_path=r"C:\Users\akkid\AppData\Local\Google\Chrome\Application\chrome.exe", headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise")
    with page.expect_popup() as newPageInfo:
        page.get_by_text("Free Access to Interview").click()     #new page opens
        childPage = newPageInfo.value
        text = childPage.locator(".red").text_content()
        print(text)
        words = text.split("at")
        email = words[1].strip().split(" ")[0]
        assert email == "mentor@rahulshettyacademy.com"


