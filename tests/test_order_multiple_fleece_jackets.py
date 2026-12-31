#
# 12/1/26 - 8 trxs
#

from pages.menu_page import MenuPage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.fleece_page import FleecePage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.transaction_logger import execute_transaction

def test_01_SelectBlueFleeceProduct(driver):
    print("\nStarting test_01_SelectBlueFleeceProduct transaction")
    product_page = ProductsPage(driver)
    fleece_page = FleecePage(driver)
    product_page.select_blue_fleece()
    assert fleece_page.header_visible("Fleece Jacket - Blue"), "Fleece page header is not visible"
    print("Ended test_01_SelectBlueFleeceProduct transaction")

def test_02_SetBlueFleeceQuantity(driver):
    print("\nStarting test_02_SetBlueFleeceQuantity transaction")
    fleece_page = FleecePage(driver)
    fleece_page.click_plus_icon(5)
    fleece_page.quantity_value(5)
    print("Ended test_02_SetBlueFleeceQuantity transaction")

def test_03_AddBlueFleeceToCart(driver):
    print("\nStarting test_03_AddBlueFleeceToCart transaction")
    fleece_page = FleecePage(driver)
    fleece_page.click_add_to_cart_button()
    assert fleece_page.cart_with_items_visible(5,timeout=30), "Cart with 5 items is not visible"
    fleece_page.click_back_to_products_icon()
    print("Ended test_03_AddBlueFleeceToCart transaction")

def test_04_SelectBrownFleeceProduct(driver):
    print("\nStarting test_04_SelectBrownFleeceProduct transaction")
    product_page = ProductsPage(driver)
    fleece_page = FleecePage(driver)
    product_page.select_brown_fleece()
    assert fleece_page.header_visible("Fleece Jacket - Brown"), "Fleece page header is not visible"
    print("Ended test_04_SelectBrownFleeceProduct transaction")

def test_05_SetBrownFleeceQuantity(driver):
    print("\nStarting test_05_SetBrownFleeceQuantity transaction")
    fleece_page = FleecePage(driver)
    fleece_page.click_plus_icon(5)
    fleece_page.quantity_value(5)
    print("Ended test_05_SetBrownFleeceQuantity transaction")

def test_06_AddBrownFleeceToCart(driver):
    print("\nStarting test_06_AddBrownFleeceToCart transaction")
    fleece_page = FleecePage(driver)
    fleece_page.click_add_to_cart_button()
    assert fleece_page.cart_with_items_visible(10,timeout=30), "Cart with 10 items is not visible"
    fleece_page.click_back_to_products_icon()
    print("Ended test_06_AddBrownFleeceToCart transaction")

def test_07_SelectGreenFleeceProduct(driver):
    print("\nStarting test_07_SelectGreenFleeceProduct transaction")
    product_page = ProductsPage(driver)
    fleece_page = FleecePage(driver)
    product_page.select_green_fleece()
    assert fleece_page.header_visible("Fleece Jacket - Green"), "Fleece page header is not visible"
    print("Ended test_07_SelectGreenFleeceProduct transaction")

def test_08_SetGreenFleeceQuantity(driver):
    print("\nStarting test_08_SetGreenFleeceQuantity transaction")
    fleece_page = FleecePage(driver)
    fleece_page.click_plus_icon(5)
    fleece_page.quantity_value(5)
    print("Ended test_08_SetGreenFleeceQuantity transaction")

def test_09_AddGreenFleeceToCart(driver):
    print("\nStarting test_09_AddGreenFleeceToCart transaction")
    fleece_page = FleecePage(driver)
    fleece_page.click_add_to_cart_button()
    assert fleece_page.cart_with_items_visible(15,timeout=30), "Cart with 15 items is not visible"
    fleece_page.click_back_to_products_icon()
    print("Ended test_09_AddGreenFleeceToCart transaction")

def test_10_SelectGreyFleeceProduct(driver):
    print("\nStarting test_10_SelectGreyFleeceProduct transaction")
    product_page = ProductsPage(driver)
    fleece_page = FleecePage(driver)
    product_page.select_grey_fleece()
    assert fleece_page.header_visible("Fleece Jacket - Grey"), "Fleece page header is not visible"
    print("Ended test_10_SelectGreyFleeceProduct transaction")

def test_11_SetGreyFleeceQuantity(driver):
    print("\nStarting test_11_SetGreyFleeceQuantity transaction")
    fleece_page = FleecePage(driver)
    fleece_page.click_plus_icon(5)
    fleece_page.quantity_value(5)
    print("Ended test_11_SetGreyFleeceQuantity transaction")

def test_12_AddPinkFleeceToCart(driver):
    print("\nStarting test_12_AddPinkFleeceToCart transaction")
    fleece_page = FleecePage(driver)
    fleece_page.click_add_to_cart_button()
    assert fleece_page.cart_with_items_visible(20,timeout=30), "Cart with 20 items is not visible"
    fleece_page.click_back_to_products_icon()
    print("Ended test_12_AddPinkFleeceToCart transaction")

def test_13_SelectRedFleeceProduct(driver):
    print("\nStarting test_13_SelectRedFleeceProduct transaction")
    product_page = ProductsPage(driver)
    fleece_page = FleecePage(driver)
    product_page.select_red_fleece()
    assert fleece_page.header_visible("Fleece Jacket - Red"), "Fleece page header is not visible"
    print("Ended test_13_SelectRedFleeceProduct transaction")

def test_14_SetRedFleecekQuantity(driver):
    print("\nStarting test_14_SetRedFleecekQuantity transaction")
    fleece_page = FleecePage(driver)
    fleece_page.click_plus_icon(5)
    fleece_page.quantity_value(5)
    print("Ended test_14_SetRedFleecekQuantity transaction")

def test_15_AddRedFleeceToCart(driver):
    print("\nStarting test_15_AddRedFleeceToCart transaction")
    fleece_page = FleecePage(driver)
    fleece_page.click_add_to_cart_button()
    assert fleece_page.cart_with_items_visible(25,timeout=30), "Cart with 25 items is not visible"
    fleece_page.click_back_to_products_icon()
    print("Ended test_15_AddRedFleeceToCart transaction")

def test_16_ProceedToCheckout(driver):
    print("\nStarting test_16_ProceedToCheckout transaction")
    product_page = ProductsPage(driver)
    cart_page = CartPage(driver)
    login_page = LoginPage(driver)
    product_page.click_shopping_cart_icon()
    assert cart_page.header_visible(),"Cart page header is not visible"
    assert cart_page.twentyfive_fleece_pretax_amount_visible(), "Pretax amount for 25 fleece is not visible"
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
    print("\nStarting test_18_EnterShippingInfo transaction")
    checkout_page = CheckoutPage(driver)
    checkout_page.enter_fullname("Test User")
    checkout_page.enter_address_line_1("123 Street")
    checkout_page.enter_address_line_2("#456")
    checkout_page.enter_city("Sunnyvale")
    checkout_page.enter_state("California")
    checkout_page.enter_zipcode("94087")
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
    assert checkout_page.twentyfive_fleece_posttax_amount_visible(), "Posttax amount for 25 fleece is not visible or is incorrect"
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
