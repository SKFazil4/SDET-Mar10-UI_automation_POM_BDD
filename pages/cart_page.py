from pages.base_page import BasePage


class CartPage(BasePage):

    CART_ITEMS = "div.cart-list.space-y-4 > div"
    CHECKOUT_BTN = "button:has-text('Checkout')"

    def increase_quantity_if_price_less_than(self, price_limit):

        products = self.page.locator(self.CART_ITEMS)

        for i in range(products.count()):

            product = products.nth(i)

            price_text = product.locator(
                "div:has(p:text('Price')) p.font-bold.font-oswald.text-lg"
            ).inner_text()

            price = float(price_text.replace("$", ""))

            if price < price_limit:

                product.get_by_role("button", name="+").click()

                total_text = product.locator(
                    "div:has(p:text('Total')) p.font-bold.font-oswald.text-lg"
                ).inner_text()

                total = float(total_text.replace("$", ""))

                assert total > price

    def click_checkout(self):
        self.click(self.CHECKOUT_BTN)