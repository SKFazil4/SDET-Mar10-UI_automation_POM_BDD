from pages.base_page import BasePage
from utils.config import BASE_URL


class LoginPage(BasePage):

    EMAIL = "#email"
    PASSWORD = "#password"
    LOGIN_BTN = "button:has-text('Login')"

    def navigate_to_login(self):
        self.navigate(f"{BASE_URL}/login")

    def login(self, email, password):
        self.fill(self.EMAIL, email)
        self.fill(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)