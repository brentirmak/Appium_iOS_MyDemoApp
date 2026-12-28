from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class CartPage(BasePage):

    MYCART_PAGE_HEADER = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="My Cart"]')
    REMOVE_ITEM_BUTTON = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="Remove Item"]')
    NO_ITEMS_HEADER = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="No Items"]')
    GO_SHOPPING_BUTTON = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="Go Shopping"]')
    PROCEED_TO_CHECKOUT_BUTTON = (AppiumBy.XPATH,'//XCUIElementTypeButton[@name="ProceedToCheckout"]')

    PRETAX_CART_AMOUNT_FOR_ONE_BACKPACK = (AppiumBy.ACCESSIBILITY_ID,'$29.99')
    PRETAX_CART_AMOUNT_FOR_THIRTY_BACKPACKS = (AppiumBy.ACCESSIBILITY_ID,'$899.70')
    PRETAX_CART_AMOUNT_FOR_FIVE_BIKELIGHTS = (AppiumBy.ACCESSIBILITY_ID,'$49.95')
    PRETAX_CART_AMOUNT_FOR_TWO_TSHIRTS = (AppiumBy.ACCESSIBILITY_ID,'$31.98')
    PRETAX_CART_AMOUNT_FOR_TWENTYFIVE_TSHIRTS = (AppiumBy.ACCESSIBILITY_ID,'$399.75')
    PRETAX_CART_AMOUNT_FOR_TEN_ONESIES = (AppiumBy.ACCESSIBILITY_ID,'$79.90')
    PRETAX_CART_AMOUNT_FOR_FIFTEEN_FLEECES = (AppiumBy.ACCESSIBILITY_ID,'$749.85')
    PRETAX_CART_AMOUNT_FOR_TWENTYFIVE_FLEECES = (AppiumBy.ACCESSIBILITY_ID,'$1249.75')

    PRETAX_CART_AMOUNT_FOR_BULK1_ORDER = (AppiumBy.ACCESSIBILITY_ID,'$889.70')


    def header_visible(self, timeout=30):
        print("Will confirm that the MyCart page header is visible")
        return self.is_visible(self.MYCART_PAGE_HEADER)
    
    def no_items_in_cart_visible(self, timeout=30):
        print("Will confirm that the No Items header is visible")
        return self.is_visible(self.NO_ITEMS_HEADER)
    
    def click_remove_item_button(self, timeout=30):
        print("Will click on Remove Item button")
        self.click(self.REMOVE_ITEM_BUTTON)
        print("Clicked on Remove Item button")

    def click_go_shopping_button(self, timeout=30):
        print("Will click on Go Shopping button")
        self.click(self.GO_SHOPPING_BUTTON)
        print("Clicked on Go Shopping button")

    def click_proceed_to_checkout_button(self, timeout=30):
        print("Will click on the Proceed to Checkout button")
        self.click(self.PROCEED_TO_CHECKOUT_BUTTON)
        print("Clicked on Proceed to Checkout button")

    def one_greenbackpack_pretax_amount_visible(self, tieout=30):
        print("Will confirm that $29.99 is visible")
        visible = self.is_visible(self.PRETAX_CART_AMOUNT_FOR_ONE_BACKPACK)
        assert visible, f"Expected pretax amount not visible using locator: {self.PRETAX_CART_AMOUNT_FOR_ONE_BACKPACK}"
        return visible

    def thirty_backpacks_pretax_amount_visible(self, tieout=30):
        print("Will confirm that $899.70 is visible")
        visible = self.is_visible(self.PRETAX_CART_AMOUNT_FOR_THIRTY_BACKPACKS)
        assert visible, f"Expected pretax amount not visible using locator: {self.PRETAX_CART_AMOUNT_FOR_THIRTY_BACKPACKS}"
        return visible

    def five_bikelights_pretax_amount_visible(self, timeout=30):
        print("Will confirm that $49.95 is visible")
        visible = self.is_visible(self.PRETAX_CART_AMOUNT_FOR_FIVE_BIKELIGHTS)
        assert visible, f"Expected pretax amount not visible using locator: {self.PRETAX_CART_AMOUNT_FOR_FIVE_BIKELIGHTS}"
        return visible

    def two_tshirts_pretax_amount_visible(self, timeout=30):
        print("Will confirm that $31.98 is visible")
        visible = self.is_visible(self.PRETAX_CART_AMOUNT_FOR_TWO_TSHIRTS)
        assert visible, f"Expected pretax amount not visible using locator: {self.PRETAX_CART_AMOUNT_FOR_TWO_TSHIRTS}"
        return visible
    
    def twentyfive_tshirts_pretax_amount_visible(self, timeout=30):
        print("Will confirm that $399.75 is visible")
        visible = self.is_visible(self.PRETAX_CART_AMOUNT_FOR_TWENTYFIVE_TSHIRTS)
        assert visible, f"Expected pretax amount not visible using locator: {self.PRETAX_CART_AMOUNT_FOR_TWENTYFIVE_TSHIRTS}"
        return visible

    def ten_onesies_pretax_amount_visible(self, timeout=30):
        print("Will confirm that $79.90 is visible")
        visible = self.is_visible(self.PRETAX_CART_AMOUNT_FOR_TEN_ONESIES)
        assert visible, f"Expected pretax amount not visible using locator: {self.PRETAX_CART_AMOUNT_FOR_TEN_ONESIES}"
        return visible

    def fifteen_fleece_pretax_amount_visible(self, timeout=30):
        print("Will confirm that $749.85 is visible")
        visible = self.is_visible(self.PRETAX_CART_AMOUNT_FOR_FIFTEEN_FLEECES)
        assert visible, f"Expected pretax amount not visible using locator: {self.PRETAX_CART_AMOUNT_FOR_FIFTEEN_FLEECES}"
        return visible
    
    def twentyfive_fleece_pretax_amount_visible(self, timeout=30):
        print("Will confirm that $1249.75 is visible")
        visible = self.is_visible(self.PRETAX_CART_AMOUNT_FOR_TWENTYFIVE_FLEECES)
        assert visible, f"Expected pretax amount not visible using locator: {self.PRETAX_CART_AMOUNT_FOR_FIFTEEN_FLEECES}"
        return visible


    def bulk1_pretax_amount_visible(self, timeout=30):
        print("Will confirm that $889.70 is visible")
        visible = self.is_visible(self.PRETAX_CART_AMOUNT_FOR_BULK1_ORDER)
        assert visible, f"Expected pretax amount not visible using locator: {self.PRETAX_CART_AMOUNT_FOR_BULK1_ORDER}"
        return visible