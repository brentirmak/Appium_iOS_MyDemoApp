from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class FleecePage(BasePage):

    BLUE_FLEECE_HEADER = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="Sauce Labs Fleece Jacket - Blue"]')
    BROWN_FLEECE_HEADER = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="Sauce Labs Fleece Jacket - Brown"]')
    GREEN_FLEECE_HEADER = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="Sauce Labs Fleece Jacket - Green"]')
    GREY_FLEECE_HEADER = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="Sauce Labs Fleece Jacket - Grey"]')
    PINK_FLEECE_HEADER = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="Sauce Labs Fleece Jacket - Pink"]')
    RED_FLEECE_HEADER = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="Sauce Labs Fleece Jacket - Red"]')    
    BACK_TO_PRODUCTS_LINK = (AppiumBy.XPATH,'//XCUIElementTypeOther[@name="ProductDetails-screen"]/XCUIElementTypeOther[1]/XCUIElementTypeOther/XCUIElementTypeButton')
    ADD_TO_CART_BUTTON = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="Add To Cart"]')
    PLUS_ICON = (AppiumBy.ACCESSIBILITY_ID,'AddPlus Icons')
    QUANTITY = (AppiumBy.ACCESSIBILITY_ID,'Amount')

    #
    # Select Product / Add to Cart / Go Back
    #

    def click_add_to_cart_button(self, timeout=30):
        print("Will click on the Add To Cart button")
        self.click(self.ADD_TO_CART_BUTTON)
        print("Clicked on the Add To Cart button")

    def click_back_to_products_icon(self, timeout=30):
        print("Will click on the products back icon")
        self.click(self.BACK_TO_PRODUCTS_LINK)
        print("Clicked on the products back icon")

    #
    # Select Quantity
    #

    def click_plus_icon(self, number_of_plus_clicks, timeout=30):
        print(f"Will click on the plus icon {number_of_plus_clicks} times")
        for i in range(1,number_of_plus_clicks):
            self.click(self.PLUS_ICON)
        print(f"Clicked on the plus icon {number_of_plus_clicks} times")
    
    #
    # Assertions / Validations
    #

    def header_visible(self, product_name, timeout=30):
        if product_name == "Blue Fleece":
            print("Will confirm that the Blue Fleece page header is visible")
            return self.is_visible(self.BLUE_FLEECE_HEADER)
        if product_name == "Brown Fleece":
            print("Will confirm that the Brown Fleece page header is visible")
            return self.is_visible(self.BROWN_FLEECE_HEADER)
        if product_name == "Green Fleece":
            print("Will confirm that the Green Fleece page header is visible")
            return self.is_visible(self.GREEN_FLEECE_HEADER)
        if product_name == "Grey Fleece":
            print("Will confirm that the Grey Fleece page header is visible")
            return self.is_visible(self.GREY_FLEECE_HEADER)
        if product_name == "Pink Fleece":
            print("Will confirm that the Pink Fleece page header is visible")
            return self.is_visible(self.PINK_FLEECE_HEADER)
        if product_name == "Red Fleece":
            print("Will confirm that the Red Fleece page header is visible")
            return self.is_visible(self.RED_FLEECE_HEADER)
        
    def quantity_value(self, expected_value, timeout=30):
        print("Will return the quantity of the fleeces")
        element = WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(self.QUANTITY))
        # On iOS/Appium, quantity text often lives in `text`, `value`, or `label`
        value = (element.text or element.get_attribute("value") or element.get_attribute("label")or "").strip()
        print(f"Quantity value: {value}")
        assert int(value) == expected_value, f"Expected quantity to be {expected_value}, but got {value}"
        return value

    def cart_with_items_visible(self, expected_items, timeout=30):
        print(f"Will confirm that the cart with {expected_items} items is visible")

        cart_locator = (AppiumBy.XPATH,
            f'//XCUIElementTypeStaticText[@name="{expected_items}"]'
        )

        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(cart_locator)
            )
            return True
        except TimeoutException:
            return False
