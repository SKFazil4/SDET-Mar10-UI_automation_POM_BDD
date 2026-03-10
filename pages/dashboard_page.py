from pages.base_page import BasePage


class DashboardPage(BasePage):

    PRODUCTS = "div.products > div"
    CART_ICON = "div.profile span[role='button']"

    def wait_for_products(self):
        self.page.locator("div.products").wait_for(state="visible")

    def add_products_below_price(self, price_limit):

        products = self.page.locator(self.PRODUCTS)
        count = products.count()

        for i in range(count):

            product = products.nth(i)

            price_text = product.locator(
                "span.text-lg.font-bold"
            ).inner_text()

            price = float(price_text.replace("$", ""))

            if price < price_limit:
                product.get_by_role(
                    "button",
                    name="Add to cart"
                ).click()

    def open_cart(self):
        self.click(self.CART_ICON)