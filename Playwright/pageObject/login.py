from .dashboard import DashboardPage

class LoginPage:

    def __init__(self, page):
        self.page = page


    def navigate(self):
        self.page.goto("https://rahulshettyacademy.com/client/#/auth/login")


    def login(self, email, password):
        self.page.get_by_placeholder("email@example.com").fill(email)
        self.page.locator("#userPassword").fill(password)
        self.page.get_by_role("button", name="Login").click()
        dashboardPage = DashboardPage(self.page)
        return dashboardPage
        
