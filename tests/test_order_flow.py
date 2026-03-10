from pytest_bdd import scenario
# import step definitions so they are registered
from steps.order_steps import *

@scenario('../features/order.feature', 'User places order successfully')
def test_user_places_order_successfully():
    pass