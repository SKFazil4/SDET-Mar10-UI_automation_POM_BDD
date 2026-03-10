from pages.base_page import BasePage


class CheckoutInfoPage(BasePage):

    FIRST_NAME = "div.form-group:has(label:text('First Name')) input"
    LAST_NAME = "div.form-group:has(label:text('Last Name')) input"
    ZIP = "div.form-group:has(label:text('Zip Code')) input"
    CONTINUE_BTN = "button:has-text('Continue')"

    def fill_information(self, first, last, zip):

        self.fill(self.FIRST_NAME, first)
        self.fill(self.LAST_NAME, last)
        self.fill(self.ZIP, zip)

    def continue_checkout(self):
        self.click(self.CONTINUE_BTN)