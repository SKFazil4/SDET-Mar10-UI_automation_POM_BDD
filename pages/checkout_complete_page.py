from pages.base_page import BasePage
from playwright.sync_api import expect


class CheckoutCompletePage(BasePage):

    SUCCESS_TEXT = "Thank you for your order!"

    def verify_order_success(self):
        expect(
            self.page.get_by_text(self.SUCCESS_TEXT)
        ).to_be_visible()