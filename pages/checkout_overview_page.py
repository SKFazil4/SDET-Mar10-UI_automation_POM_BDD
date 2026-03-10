from pages.base_page import BasePage


class CheckoutOverviewPage(BasePage):

    FINISH_BTN = "button:has-text('Finish')"

    def finish_order(self):
        self.click(self.FINISH_BTN)