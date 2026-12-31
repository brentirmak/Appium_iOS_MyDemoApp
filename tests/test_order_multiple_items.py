#
# 12/1/26 - 16 trxs
#
from pages.menu_page import MenuPage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.backpack_page import BackpackPage
from pages.fleece_page import FleecePage
from pages.tshirt_page import TShirtPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.transaction_logger import execute_transaction

def test_01_SelectRedBackpackProduct(driver):
    print("\nStarting test_01_SelectRedBackpackProduct transaction")
    product_page = ProductsPage(driver)
    backpack_page = BackpackPage(driver)
    product_page.select_red_backpack()
    assert backpack_page.header_visible("Backpack - Red"), "Backpack page header is not visible"
    print("Ended test_01_SelectRedBackpackProduct transaction")

def test_02_SetRedBackpackQuantity(driver):
    print("\nStarting test_02_SetRedBackpackQuantity transaction")
    backpack_page = BackpackPage(driver)
    backpack_page.click_plus_icon(5)
    backpack_page.quantity_value(5) # Baked in assertion
    print("Ended test_02_SetRedBackpackQuantity transaction")

def test_03_AddBackpackToCart(driver):
    print("\nStarting test_03_AddBackpackToCart transaction")
    backpack_page = BackpackPage(driver)
    backpack_page.click_add_to_cart_button()
    assert backpack_page.cart_with_items_visible(5,timeout=30), "Cart with 5 items is not visible"
    backpack_page.click_back_to_products_icon()
    print("Ended test_03_AddBackpackToCart transaction")

def test_04_SelectRedFleeceProduct(driver):
    print("\nStarting test_04_SelectRedFleeceProduct transaction")
    fleece_page = FleecePage(driver)
    product_page = ProductsPage(driver)
    product_page.select_red_fleece()
    assert fleece_page.header_visible("Fleece Jacket - Red"), "Fleece page header is not visible"
    print("Ended test_04_SelectRedFleeceProduct transaction")

def test_05_SetRedFleeceQuantity(driver):
    print("\nStarting test_05_SetRedFleeceQuantity transaction")
    fleece_page = FleecePage(driver)
    fleece_page.click_plus_icon(10)
    fleece_page.quantity_value(10)
    print("Ended test_05_SetRedFleeceQuantity transaction")

def test_06_AddFleeceToCart(driver):
    print("\nStarting test_06_AddFleeceToCart transaction")
    fleece_page = FleecePage(driver)
    fleece_page.click_add_to_cart_button()
    assert fleece_page.cart_with_items_visible(15,timeout=30), "Cart with 15 items is not visible"
    fleece_page.click_back_to_products_icon()
    print("Ended test_06_AddFleeceToCart transaction")

def test_07_SelectRedTShirtProduct(driver):
    print("\nStarting test_07_SelectRedTShirtProduct transaction")
    tshirt_page = TShirtPage(driver)
    product_page = ProductsPage(driver)
    product_page.select_red_tshirt()
    assert tshirt_page.header_visible("T-Shirt Red"), "T-Shirt Red page header is not visible"
    print("Ended test_07_SelectRedTShirtProduct transaction")

def test_08_SetRedTShirtQuantity(driver):
    print("\nStarting test_08_SetRedTShirtQuantity transaction")
    tshirt_page = TShirtPage(driver)
    tshirt_page.click_plus_icon(15)
    tshirt_page.quantity_value(15)
    print("Ended test_08_SetRedTShirtQuantity transaction")

def test_09_AddTShirtToCart(driver):
    print("\nStarting test_09_AddTShirtToCart transaction")
    tshirt_page = TShirtPage(driver)
    tshirt_page.click_add_to_cart_button()
    assert tshirt_page.cart_with_items_visible(30,timeout=30), "Cart with 30 item is not visible"
    tshirt_page.click_back_to_products_icon()
    print("Ended test_09_AddTShirtToCart transaction")

def test_10_GoToShoppingCart(driver):
    print("\nStarting test_10_GoToShoppingCart transaction")
    product_page = ProductsPage(driver)
    cart_page = CartPage(driver)
    product_page.click_shopping_cart_icon()
    assert cart_page.header_visible(),"Cart page header is not visible"
    assert cart_page.bulk1_pretax_amount_visible(),"Bulk pretax amount is not visible"
    print("Ended test_10_GoToShoppingCart transaction")

def test_11_ProceedToCheckout(driver):
    print("\nStarting test_11_ProceedToCheckout transaction")
    cart_page = CartPage(driver)
    login_page = LoginPage(driver)
    cart_page.click_proceed_to_checkout_button()
    assert login_page.header_visible(), "Login page header is not visible"
    print("Login header is visible")
    print("Ended test_11_ProceedToCheckout transaction")

def test_12_Login(driver):
    print("\nStarting test_12_Login transaction")
    login_page = LoginPage(driver)
    checkout_page = CheckoutPage(driver)
    login_page.enter_username("bob@example.com")
    login_page.enter_password("10203040")
    login_page.click_login_button()
    assert checkout_page.header_visible(),"Checkout page header is not visible"
    print("Checkout header is visible")
    print("Ended test_12_Login transaction")

def test_13_EnterShippingInfo(driver):
    print("\nStarting test_13_EnterShippingInfo transaction")
    checkout_page = CheckoutPage(driver)
    checkout_page.enter_fullname("Ben Michael")
    checkout_page.enter_address_line_1("555 Middle St")
    checkout_page.enter_address_line_2("Apt X10")
    checkout_page.enter_city("San Jose")
    checkout_page.enter_state("California")
    checkout_page.enter_zipcode("95112")
    checkout_page.enter_country("USA")
    checkout_page.click_to_payment_button()
    assert checkout_page.enter_payment_method_header_visible(),"Enter payment method header is not visible"
    print("Enter payment method header is visible")
    print("Ended test_13_EnterShippingInfo transaction")

def test_14_EnterPaymentInfo(driver):
    print("\nStarting test_14_EnterPaymentInfo transaction")
    checkout_page = CheckoutPage(driver)
    checkout_page.enter_creditcard_fullname("Jenny Smith"),
    checkout_page.enter_creditcard_number("4444444444444444"),
    checkout_page.enter_creditcard_exp_date("03/27"),
    checkout_page.enter_creditcard_security_code("777"),
    checkout_page.click_review_order_button(),
    checkout_page.review_your_order_header_visible(),
    assert checkout_page.bulk1_posttax_amount_visible(),"The posttax amount is not visible or is incorrect"
    print("Review your order header is visible")
    print("Ended test_14_EnterPaymentInfo transaction")

def test_15_PlaceOrder(driver):
    print("\nStarting test_15_PlaceOrder transaction")
    checkout_page = CheckoutPage(driver)
    checkout_page.click_place_order_button(),
    assert checkout_page.checkout_complete_header_visible(),"Checkout complete header is not visible"
    print("Ended test_15_PlaceOrder transaction")

def test_16_Cleanup(driver):
    print("\nStarting test_16_Cleanup transaction")     
    checkout_page = CheckoutPage(driver)
    product_page = ProductsPage(driver)
    cart_page = CartPage(driver)
    menu_page = MenuPage(driver)
    login_page = LoginPage(driver)
    checkout_page.click_continue_shopping_button()
    product_page.click_shopping_cart_icon()
    cart_page.click_remove_item_button()
    cart_page.click_remove_item_button()
    cart_page.click_remove_item_button()
    assert cart_page.no_items_in_cart_visible(), "No items in cart text is not visible"
    cart_page.click_go_shopping_button()
    product_page.click_more_icon()
    assert menu_page.mydemoapp_logo_visible(), "MyDemoApp logo is not visible"
    menu_page.click_logout()
    assert login_page.header_visible(), "Login page geader is not visible"
    print("Login header is visible")
    print("Ended test_16_Cleanup transaction")
