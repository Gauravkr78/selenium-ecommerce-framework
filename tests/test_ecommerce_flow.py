from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_complete_ecommerce_flow(driver):
    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)

    login.open()
    login.login("standard_user", "secret_sauce")

    inventory.add_product_to_cart()
    inventory.go_to_cart()

    cart.click_checkout()

    checkout.fill_checkout_info("Gaurav", "Kumar", "600001")
    checkout.finish_order()

    assert checkout.is_order_successful()


def test_checkout_without_product(driver):
    login = LoginPage(driver)
    cart = CartPage(driver)

    login.open()
    login.login("standard_user", "secret_sauce")

    driver.get("https://www.saucedemo.com/cart.html")
    cart.click_checkout()

    assert "checkout-step-one" in driver.current_url