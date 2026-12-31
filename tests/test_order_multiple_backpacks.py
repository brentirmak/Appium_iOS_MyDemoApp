#
# 12/1/26 - 8 trxs
#

from pages.menu_page import MenuPage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.backpack_page import BackpackPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.transaction_logger import execute_transaction
from selenium.webdriver.support import expected_conditions as EC

def test_01_SelectBlackBackpackProduct(driver):
    print("\nStarting test_01_SelectBlackBackpackProduct transaction")
    product_page = ProductsPage(driver)
    backpack_page = BackpackPage(driver)
    product_page.select_black_backpack()
    assert backpack_page.header_visible("Backpack - Black"), "Backpack page header is not visible"
    print("Ended test_01_SelectBlackBackpackProduct transaction")

def test_02_SetBlackBackpackQuantity(driver):
    print("\nStarting test_02_SetBlackBackpackQuantity transaction")
    backpack_page = BackpackPage(driver)
    backpack_page.click_plus_icon(5)
    backpack_page.quantity_value(5)
    print("Ended test_02_SetBlackBackpackQuantity transaction")

def test_03_AddBlackBackpacksToCart(driver):
    print("\nStarting test_03_AddBlackBackpacksToCart transaction")
    backpack_page = BackpackPage(driver)
    backpack_page.click_add_to_cart_button()
    assert backpack_page.cart_with_items_visible(5,timeout=30), "Cart with 5 items is not visible"
    backpack_page.click_back_to_products_icon()
    print("Ended test_03_AddBlackBackpacksToCart transaction")

def test_04_SelectGreenBackpackProduct(driver):
    print("\nStarting test_04_SelectGreenBackpackProduct transaction")
    product_page = ProductsPage(driver)
    backpack_page = BackpackPage(driver)
    product_page.select_green_backpack()
    assert backpack_page.header_visible("Backpack - Green"), "Backpack page header is not visible"
    print("Ended test_04_SelectGreenBackpackProduct transaction")

def test_05_SetGreenBackpackQuantity(driver):
    print("\nStarting test_05_SetGreenBackpackQuantity transaction")
    backpack_page = BackpackPage(driver)
    backpack_page.click_plus_icon(5)
    backpack_page.quantity_value(5)
    print("Ended test_05_SetGreenBackpackQuantity transaction")

def test_06_AddGreenBackpacksToCart(driver):
    print("\nStarting test_06_AddGreenBackpacksToCart transaction")
    backpack_page = BackpackPage(driver)
    backpack_page.click_add_to_cart_button()
    assert backpack_page.cart_with_items_visible(10,timeout=30), "Cart with 10 items is not visible"
    backpack_page.click_back_to_products_icon()
    print("Ended test_06_AddGreenBackpacksToCart transaction")

def test_07_SelectOrangeBackpackProduct(driver):
    print("\nStarting test_07_SelectOrangeBackpackProduct transaction")
    product_page = ProductsPage(driver)
    backpack_page = BackpackPage(driver)
    product_page.select_orange_backpack()
    assert backpack_page.header_visible("Backpack - Orange"), "Backpack page header is not visible"
    print("Ended test_07_SelectOrangeBackpackProduct transaction")

def test_08_SetOrangeBackpackQuantity(driver):
    print("\nStarting test_08_SetOrangeBackpackQuantity transaction")
    backpack_page = BackpackPage(driver)
    backpack_page.click_plus_icon(5)
    backpack_page.quantity_value(5)
    print("Ended test_08_SetOrangeBackpackQuantity transaction")

def test_09_AddOrangeBackpacksToCart(driver):
    print("\nStarting test_09_AddOrangeBackpacksToCart transaction")
    backpack_page = BackpackPage(driver)
    backpack_page.click_add_to_cart_button()
    assert backpack_page.cart_with_items_visible(15,timeout=30), "Cart with 15 items is not visible"
    backpack_page.click_back_to_products_icon()
    print("Ended test_09_AddOrangeBackpacksToCart transaction")

def test_10_SelectRedBackpackProduct(driver):
    print("\nStarting test_10_SelectRedBackpackProduct transaction")
    product_page = ProductsPage(driver)
    backpack_page = BackpackPage(driver)
    product_page.select_red_backpack()
    assert backpack_page.header_visible("Backpack - Red"), "Backpack page header is not visible"
    print("Ended test_10_SelectRedBackpackProduct transaction")

def test_11_SetRedBackpackQuantity(driver):
    print("\nStarting test_11_SetRedBackpackQuantity transaction")
    backpack_page = BackpackPage(driver)
    backpack_page.click_plus_icon(5)
    backpack_page.quantity_value(5)
    print("Ended test_11_SetRedBackpackQuantity transaction")

def test_12_AddRedBackpacksToCart(driver):
    print("\nStarting test_12_AddRedBackpacksToCart transaction")
    backpack_page = BackpackPage(driver)
    backpack_page.click_add_to_cart_button()
    assert backpack_page.cart_with_items_visible(20,timeout=30), "Cart with 20 items is not visible"
    backpack_page.click_back_to_products_icon()
    print("Ended test_12_AddRedBackpacksToCart transaction")

def test_13_SelectVioletBackpackProduct(driver):
    print("\nStarting test_13_SelectVioletBackpackProduct transaction")
    product_page = ProductsPage(driver)
    backpack_page = BackpackPage(driver)
    product_page.select_violet_backpack()
    assert backpack_page.header_visible("Backpack - Violet"), "Backpack page header is not visible"
    print("Ended test_13_SelectVioletBackpackProduct transaction")

def test_14_SetVioletBackpackQuantity(driver):
    print("\nStarting test_14_SetVioletBackpackQuantity transaction")
    backpack_page = BackpackPage(driver)
    backpack_page.click_plus_icon(5)
    backpack_page.quantity_value(5)
    print("Ended test_14_SetVioletBackpackQuantity transaction")

def test_15_AddVioletBackpacksToCart(driver):
    print("\nStarting test_15_AddVioletBackpacksToCart transaction")
    backpack_page = BackpackPage(driver)
    backpack_page.click_add_to_cart_button()
    assert backpack_page.cart_with_items_visible(25,timeout=30), "Cart with 25 items is not visible"
    backpack_page.click_back_to_products_icon()
    print("Ended test_15_AddVioletBackpacksToCart transaction")

def test_16_SelectYellowBackpackProduct(driver):
    print("\nStarting test_16_SelectYellowBackpackProduct transaction")
    product_page = ProductsPage(driver)
    backpack_page = BackpackPage(driver)
    product_page.select_yellow_backpack()
    assert backpack_page.header_visible("Backpack - Yellow"), "Backpack page header is not visible"
    print("Ended test_16_SelectYellowBackpackProduct transaction")

def test_17_SetYellowBackpackQuantity(driver):
    print("\nStarting test_17_SetYellowBackpackQuantity transaction")
    backpack_page = BackpackPage(driver)
    backpack_page.click_plus_icon(5)
    backpack_page.quantity_value(5)
    print("Ended test_17_SetYellowBackpackQuantity transaction")

def test_18_AddYellowBackpacksToCart(driver):
    print("\nStarting test_18_AddYellowBackpacksToCart transaction")
    backpack_page = BackpackPage(driver)
    backpack_page.click_add_to_cart_button()
    assert backpack_page.cart_with_items_visible(30,timeout=30), "Cart with 30 items is not visible"
    backpack_page.click_back_to_products_icon()
    print("Ended test_18_AddYellowBackpacksToCart transaction")

def test_19_ProceedToCheckout(driver):
    print("\nStarting test_19_ProceedToCheckout transaction")
    product_page = ProductsPage(driver)
    cart_page = CartPage(driver)
    login_page = LoginPage(driver)
    product_page.click_shopping_cart_icon()
    assert cart_page.header_visible(),"Cart page header is not visible"
    assert cart_page.thirty_backpacks_pretax_amount_visible(), "Pretax amount for 30 backpacks is not visible"
    cart_page.click_proceed_to_checkout_button()
    assert login_page.header_visible(), "Login page header is not visible"
    print("Login header is visible")
    print("Ended test_19_ProceedToCheckout transaction")

def test_20_Login(driver):
    print("\nStarting test_20_Login transaction")
    login_page = LoginPage(driver)
    checkout_page = CheckoutPage(driver)
    login_page.enter_username("visual@example.com")
    login_page.enter_password("10203040")
    login_page.click_login_button()
    assert checkout_page.header_visible(),"Checkout page header is not visible"
    print("Checkout header is visible")
    print("Ended test_20_Login transaction")

def test_21_EnterShippingInfo(driver):
    print("\nStarting test_21_EnterShippingInfo transaction")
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
    print("Ended test_21_EnterShippingInfo transaction")

def test_22_EnterPaymentInfo(driver):
    print("\nStarting test_22_EnterPaymentInfo transaction")
    checkout_page = CheckoutPage(driver)
    checkout_page.enter_creditcard_fullname("Test User")
    checkout_page.enter_creditcard_number("1234123412341234")
    checkout_page.enter_creditcard_exp_date("03/28")
    checkout_page.enter_creditcard_security_code("123")
    checkout_page.click_review_order_button()
    assert checkout_page.thirty_backpacks_posttax_amount_visible(), "Posttax amount for 30 backpacks is not visible or is incorrect"
    assert checkout_page.review_your_order_header_visible(), "Review your order header is not visible"
    print("Review your order header is visible")
    print("Ended test_22_EnterPaymentInfo transaction")

def test_23_PlaceOrder(driver):
    print("\nStarting test_23_PlaceOrder transaction")
    checkout_page = CheckoutPage(driver)
    checkout_page.click_place_order_button()
    assert checkout_page.checkout_complete_header_visible(), "Checkout complete header is visible"
    print("Ended test_23_PlaceOrder transaction")

def test_24_Cleanup(driver):
    print("\nStarting test_24_Cleanup transaction")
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
    cart_page.click_remove_item_button()
    assert cart_page.no_items_in_cart_visible(), "No items in cart text is not visible"
    cart_page.click_go_shopping_button()
    product_page.click_more_icon()
    assert menu_page.mydemoapp_logo_visible(), "MyDemoApp logo is not visible"
    menu_page.click_logout()
    assert login_page.header_visible(),"Login page header is not visible"
    print("Login header is visible")
    print("Ended test_24_Cleanup transaction")
