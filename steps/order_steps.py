from pytest_bdd import scenarios, given, when, then
from utils.config import EMAIL, PASSWORD
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.cart_page import CartPage
from pages.checkout_info_page import CheckoutInfoPage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.checkout_complete_page import CheckoutCompletePage

scenarios("../features/order.feature")


@given("user is logged into the application")
def login(page):

    login = LoginPage(page)

    login.navigate_to_login()

    login.login(EMAIL, PASSWORD)


@when("user adds products cheaper than 75 dollars")
def add_products(page):

    dashboard = DashboardPage(page)

    dashboard.wait_for_products()

    dashboard.add_products_below_price(75)

    dashboard.open_cart()


@when("user increases quantity for items cheaper than 50 dollars")
def update_cart(page):

    cart = CartPage(page)

    cart.increase_quantity_if_price_less_than(50)

    cart.click_checkout()


@when("user completes checkout")
def checkout(page):

    info = CheckoutInfoPage(page)

    overview = CheckoutOverviewPage(page)

    info.fill_information("John", "Doe", "500081")

    info.continue_checkout()

    overview.finish_order()


@then("order should be placed successfully")
def verify(page):

    complete = CheckoutCompletePage(page)

    complete.verify_order_success()