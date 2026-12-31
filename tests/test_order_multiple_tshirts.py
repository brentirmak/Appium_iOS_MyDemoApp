#
# 12/1/26 - 8 trxs
#

from pages.menu_page import MenuPage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.tshirt_page import TShirtPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.transaction_logger import execute_transaction

def test_01_SelectBlackTShirtProduct(driver):
    print("\nStarting test_01_SelectBlackTShirtProduct transaction")
    product_page = ProductsPage(driver)
    tshirt_page = TShirtPage(driver)
    product_page.select_black_tshirt()
    assert tshirt_page.header_visible("T-Shirt - Black"), "T-Shirt page header is not visible"
    print("Ended test_01_SelectBlackTShirtProduct transaction")

def test_02_SetBlackTShirtQuantity(driver):
    print("\nStarting test_02_SetBlackTShirtQuantity transaction")
    tshirt_page = TShirtPage(driver)
    tshirt_page.click_plus_icon(5)
    tshirt_page.quantity_value(5)
    print("Ended test_02_SetBlackTShirtQuantity transaction")

def test_03_AddBlackTShirtsToCart(driver):
    print("\nStarting test_03_AddBlackTShirtsToCart transaction")
    tshirt_page = TShirtPage(driver)
    tshirt_page.click_add_to_cart_button()
    assert tshirt_page.cart_with_items_visible(5,timeout=30), "Cart with 5 items is not visible"
    tshirt_page.click_back_to_products_icon()
    print("Ended test_03_AddBlackTShirtsToCart transaction")

def test_04_SelectBlueTShirtProduct(driver):
    print("\nStarting test_04_SelectBlueTShirtProduct transaction")
    product_page = ProductsPage(driver)
    tshirt_page = TShirtPage(driver)
    product_page.select_blue_tshirt()
    assert tshirt_page.header_visible("T-Shirt - Blue"), "T-shirt page header is not visible"
    print("Ended test_04_SelectBlueTShirtProduct transaction")

def test_05_SetBlueTShirtQuantity(driver):
    print("\nStarting test_05_SetBlueTShirtQuantity transaction")
    tshirt_page = TShirtPage(driver)
    tshirt_page.click_plus_icon(5)
    tshirt_page.quantity_value(5)
    print("Ended test_05_SetBlueTShirtQuantity transaction")

def test_06_AddBlueTShirtsToCart(driver):
    print("\nStarting test_06_AddBlueTShirtsToCart transaction")
    tshirt_page = TShirtPage(driver)
    tshirt_page.click_add_to_cart_button()
    assert tshirt_page.cart_with_items_visible(10,timeout=30), "Cart with 10 items is not visible"
    tshirt_page.click_back_to_products_icon()
    print("Ended test_06_AddBlueTShirtsToCart transaction")

def test_07_SelectGreenTShirtProduct(driver):
    print("\nStarting test_07_SelectGreenTShirtProduct transaction")
    product_page = ProductsPage(driver)
    tshirt_page = TShirtPage(driver)
    product_page.select_green_tshirt()
    assert tshirt_page.header_visible("T-Shirt - Green"), "T-Shirt page header is not visible"
    print("Ended test_07_SelectGreenTShirtProduct transaction")

def test_08_SetGreenTShirtQuantity(driver):
    print("\nStarting test_08_SetGreenTShirtQuantity transaction")
    tshirt_page = TShirtPage(driver)
    tshirt_page.click_plus_icon(5)
    tshirt_page.quantity_value(5)
    print("Ended test_08_SetGreenTShirtQuantity transaction")

def test_09_AddGreenTShirtsToCart(driver):
    print("\nStarting test_09_AddGreenTShirtsToCart transaction")
    tshirt_page = TShirtPage(driver)
    tshirt_page.click_add_to_cart_button()
    assert tshirt_page.cart_with_items_visible(15,timeout=30), "Cart with 15 items is not visible"
    tshirt_page.click_back_to_products_icon()
    print("Ended test_09_AddGreenTShirtsToCart transaction")

def test_10_SelectRedTShirtProduct(driver):
    print("\nStarting test_10_SelectRedTShirtProduct transaction")
    product_page = ProductsPage(driver)
    tshirt_page = TShirtPage(driver)
    product_page.select_red_tshirt()
    assert tshirt_page.header_visible("T-Shirt - Red"), "T-Shirt page header is not visible"
    print("Ended test_10_SelectRedTShirtProduct transaction")

def test_11_SetRedTShirtQuantity(driver):
    print("\nStarting test_11_SetRedTShirtQuantity transaction")
    tshirt_page = TShirtPage(driver)
    tshirt_page.click_plus_icon(5)
    tshirt_page.quantity_value(5)
    print("Ended test_11_SetRedTShirtQuantity transaction")

def test_12_AddRedTShirtsToCart(driver):
    print("\nStarting test_12_AddRedTShirtsToCart transaction")
    tshirt_page = TShirtPage(driver)
    tshirt_page.click_add_to_cart_button()
    assert tshirt_page.cart_with_items_visible(20,timeout=30), "Cart with 20 items is not visible"
    tshirt_page.click_back_to_products_icon()
    print("Ended test_12_AddRedTShirtsToCart transaction")

def test_13_SelectYellowTShirtProduct(driver):
    print("\nStarting test_13_SelectYellowTShirtProduct transaction")
    product_page = ProductsPage(driver)
    tshirt_page = TShirtPage(driver)
    product_page.select_yellow_tshirt()
    assert tshirt_page.header_visible("T-Shirt - Yellow"), "T-Shirt page header is not visible"
    print("Ended test_13_SelectYellowTShirtProduct transaction")

def test_14_SetYellowBackpackQuantity(driver):
    print("\nStarting test_14_SetYellowBackpackQuantity transaction")
    tshirt_page = TShirtPage(driver)
    tshirt_page.click_plus_icon(5)
    tshirt_page.quantity_value(5)
    print("Ended test_14_SetYellowBackpackQuantity transaction")

def test_15_AddYellowTShirtsToCart(driver):
    print("\nStarting test_15_AddYellowTShirtsToCart transaction")
    tshirt_page = TShirtPage(driver)
    tshirt_page.click_add_to_cart_button()
    assert tshirt_page.cart_with_items_visible(25,timeout=30), "Cart with 25 items is not visible"
    tshirt_page.click_back_to_products_icon()
    print("Ended test_15_AddYellowTShirtsToCart transaction")

def test_16_ProceedToCheckout(driver):
    print("\nStarting test_16_ProceedToCheckout transaction")
    product_page = ProductsPage(driver)
    cart_page = CartPage(driver)
    login_page = LoginPage(driver)
    product_page.click_shopping_cart_icon()
    assert cart_page.header_visible(),"Cart page header is not visible"
    assert cart_page.twentyfive_tshirts_pretax_amount_visible(), "Pretax amount for 25 t-shirtss is not visible"
    cart_page.click_proceed_to_checkout_button()
    assert login_page.header_visible(), "Login page header is not visible"
    print("Login header is visible")
    print("Ended test_16_ProceedToCheckout transaction")

def test_17_Login(driver):
    print("\nStarting test_17_Login transaction")
    login_page = LoginPage(driver)
    checkout_page = CheckoutPage(driver)
    login_page.enter_username("visual@example.com")
    login_page.enter_password("10203040")
    login_page.click_login_button()
    assert checkout_page.header_visible(),"Checkout page header is not visible"
    print("Checkout header is visible")
    print("Ended test_17_Login transaction")

def test_18_EnterShippingInfo(driver):
    print("\nStarting test_21_EnterShippingInfo transaction")
    checkout_page = CheckoutPage(driver)
    checkout_page.enter_fullname("Test2 User2")
    checkout_page.enter_address_line_1("456 Street")
    checkout_page.enter_address_line_2("#789")
    checkout_page.enter_city("San Jose")
    checkout_page.enter_state("California")
    checkout_page.enter_zipcode("95112")
    checkout_page.enter_country("USA")
    checkout_page.click_to_payment_button()
    assert checkout_page.enter_payment_method_header_visible(), "Enter Payment Method header is not visible"
    print("Enter payment method header is visible")
    print("Ended test_18_EnterShippingInfo transaction")

def test_19_EnterPaymentInfo(driver):
    print("\nStarting test_19_EnterPaymentInfo transaction")
    checkout_page = CheckoutPage(driver)
    checkout_page.enter_creditcard_fullname("Test User")
    checkout_page.enter_creditcard_number("1234123412341234")
    checkout_page.enter_creditcard_exp_date("03/28")
    checkout_page.enter_creditcard_security_code("123")
    checkout_page.click_review_order_button()
    assert checkout_page.twentyfive_tshirts_posttax_amount_visible(), "Posttax amount for 25 t-shirts is not visible or is incorrect"
    assert checkout_page.review_your_order_header_visible(), "Review your order header is not visible"
    print("Review your order header is visible")
    print("Ended test_19_EnterPaymentInfo transaction")

def test_20_PlaceOrder(driver):
    print("\nStarting test_20_PlaceOrder transaction")
    checkout_page = CheckoutPage(driver)
    checkout_page.click_place_order_button()
    assert checkout_page.checkout_complete_header_visible(), "Checkout complete header is visible"
    print("Ended test_20_PlaceOrder transaction")

def test_21_Cleanup(driver):
    print("\nStarting test_21_Cleanup transaction")
    checkout_page = CheckoutPage(driver)
    cart_page = CartPage(driver)
    product_page = ProductsPage(driver)
    menu_page = MenuPage(driver)
    login_page = LoginPage(driver)
    checkout_page.click_continue_shopping_button()
    product_page.click_shopping_cart_icon()
    cart_page.click_remove_item_button()
    cart_page.click_remove_item_button()
    cart_page.click_remove_item_button()
    cart_page.click_remove_item_button()
    cart_page.click_remove_item_button()
    assert cart_page.no_items_in_cart_visible(), "No items in cart text is not visible"
    cart_page.click_go_shopping_button()
    product_page.click_more_icon()
    assert menu_page.mydemoapp_logo_visible(), "MyDemoApp logo is not visible"
    menu_page.click_logout()
    assert login_page.header_visible(),"Login page header is not visible"
    print("Login header is visible")
    print("Ended test_21_Cleanup transaction")

