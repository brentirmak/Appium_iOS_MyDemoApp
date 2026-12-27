from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BackpackPage(BasePage):

    GREEN_BACKBACK_HEADER = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="Sauce Labs Backpack - Green"]')
    BLACK_BACKBACK_HEADER = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="Sauce Labs Backpack - Black"]')
    RED_BACKBACK_HEADER = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="Sauce Labs Backpack - Red"]')
    ORANGE_BACKBACK_HEADER = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="Sauce Labs Backpack - Orange"]')
    YELLOW_BACKBACK_HEADER = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="Sauce Labs Backpack - Yellow"]')
    VIOLET_BACKBACK_HEADER = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="Sauce Labs Backpack - Violet"]')
    BACK_TO_PRODUCTS_LINK = (AppiumBy.XPATH,'//XCUIElementTypeOther[@name="ProductDetails-screen"]/XCUIElementTypeOther[1]/XCUIElementTypeOther/XCUIElementTypeButton')
    
    CART_WITH_ONE_ITEM = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="1"]')
    CART_WITH_TWO_ITEMS = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="2"]')
    CART_WITH_THREE_ITEMS = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="3"]')
    CART_WITH_FOUR_ITEMS = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="4"]')
    CART_WITH_FIVE_ITEMS = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="5"]')
    CART_WITH_SIX_ITEMS = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="6"]')
    CART_WITH_SEVEN_ITEMS = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="7"]')
    CART_WITH_EIGHT_ITEMS = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="8"]')
    CART_WITH_NINE_ITEMS = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="9"]')
    CART_WITH_TEN_ITEMS = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="10"]')
    CART_WITH_FIFTEEN_ITEMS = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="15"]')
    CART_WITH_TWENTY_ITEMS = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="20"]')
    CART_WITH_TWENTYFIVE_ITEMS = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="25"]')
    CART_WITH_THIRTY_ITEMS = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="30"]')
    
    ADD_TO_CART_BUTTON = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="Add To Cart"]')
    PLUS_ICON = (AppiumBy.ACCESSIBILITY_ID,'AddPlus Icons')
    QUANTITY = (AppiumBy.ACCESSIBILITY_ID,'Amount')

    #
    # Select Product / Add to Cart / Go Back
    #

    #def click_green_backpack_product(self, timeout=30):
    #    print("Will click on the green backpack image")
    #    self.click(self.GREEN_BACKPACK_IMAGE)
    #    print("Clicked on the green backpack image")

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
        if product_name == "Black Backpack":
            print("Will confirm that the Black Backpage page header is visible")
            return self.is_visible(self.BLACK_BACKBACK_HEADER)
        elif product_name == "Green Backpack":
            print("Will confirm that the Green Backpage page header is visible")
            return self.is_visible(self.GREEN_BACKBACK_HEADER)
        elif product_name == "Red Backpack":
            print("Will confirm that the Red Backpage page header is visible")
            return self.is_visible(self.RED_BACKBACK_HEADER)
        elif product_name == "Yellow Backpack":
            print("Will confirm that the Yellow Backpage page header is visible")
            return self.is_visible(self.YELLOW_BACKBACK_HEADER)        
        elif product_name == "Violet Backpack":
            print("Will confirm that the Violet Backpage page header is visible")
            return self.is_visible(self.VIOLET_BACKBACK_HEADER)
        elif product_name == "Orange Backpack":
            print("Will confirm that the Orange Backpage page header is visible")
            return self.is_visible(self.ORANGE_BACKBACK_HEADER)

    def quantity_value(self, expected_value, timeout=30):
        print("Will return the quantity of the backpacks")
        element = WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(self.QUANTITY))
        # On iOS/Appium, quantity text often lives in `text`, `value`, or `label`
        value = (element.text or element.get_attribute("value") or element.get_attribute("label")or "").strip()
        print(f"Quantity value: {value}")
        assert int(value) == expected_value, f"Expected quantity to be {expected_value}, but got {value}"
        return value

    def cart_with_items_visible(self, expected_items, timeout=30):
        print(f"Will confirm that the cart with {expected_items} item is visible")

        if expected_items == 1:
            cart_value = self.CART_WITH_ONE_ITEM            
        elif expected_items == 2:
            cart_value = self.CART_WITH_TWO_ITEMS
        elif expected_items == 3:
            cart_value = self.CART_WITH_THREE_ITEMS
        elif expected_items == 4:
            cart_value = self.CART_WITH_FOUR_ITEMS
        elif expected_items == 5:
            cart_value = self.CART_WITH_FIVE_ITEMS
        elif expected_items == 6:
            cart_value = self.CART_WITH_SIX_ITEM            
        elif expected_items == 7:
            cart_value = self.CART_WITH_SEVEN_ITEMS
        elif expected_items == 8:
            cart_value = self.CART_WITH_EIGHT_ITEMS
        elif expected_items == 9:
            cart_value = self.CART_WITH_NINE_ITEMS
        elif expected_items == 10:
            cart_value = self.CART_WITH_TEN_ITEMS
        elif expected_items == 15:
            cart_value = self.CART_WITH_FIFTEEN_ITEMS
        elif expected_items == 20:
            cart_value = self.CART_WITH_TWENTY_ITEMS
        elif expected_items == 25:
            cart_value = self.CART_WITH_TWENTYFIVE_ITEMS
        elif expected_items == 30:
            cart_value = self.CART_WITH_THIRTY_ITEMS
        
        try:
            self.driver.find_element(*cart_value)
            return True
        except Exception:
            return False
        
