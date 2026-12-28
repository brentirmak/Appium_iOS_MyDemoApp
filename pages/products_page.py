from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ProductsPage(BasePage):
    #
    # Backpacks
    #
    GREEN_BACKPACK_IMAGE = (AppiumBy.XPATH,'(//XCUIElementTypeImage[@name="Product Image"])[2]')
    RED_BACKPACK_ITEM = (AppiumBy.XPATH,'//*[contains(@name, "Backpack - Red") or contains(@label, "Backpack - Red")]',)
    BLACK_BACKPACK_ITEM = (AppiumBy.XPATH,'//*[contains(@name, "Backpack - Black") or contains(@label, "Backpack - Black")]',)
    ORANGE_BACKPACK_ITEM = (AppiumBy.XPATH,'//*[contains(@name, "Backpack - Orange") or contains(@label, "Backpack - Orange")]',)
    VIOLET_BACKPACK_ITEM = (AppiumBy.XPATH,'//*[contains(@name, "Backpack - Violet") or contains(@label, "Backpack - Violet")]',)
    YELLOW_BACKPACK_ITEM = (AppiumBy.XPATH,'//*[contains(@name, "Backpack - Yellow") or contains(@label, "Backpack - Yellow")]',)

    #
    # TShirt
    #
    BLACK_TSHIRT_ITEM = (AppiumBy.IOS_PREDICATE, 'name == "Product Name" AND label == "Sauce Labs Bolt T-Shirt - Black"')
    BLUE_TSHIRT_ITEM = (AppiumBy.XPATH,'//*[contains(@name, "T-Shirt - Blue") or contains(@label, "T-Shirt - Blue")]',)
    GREEN_TSHIRT_ITEM = (AppiumBy.XPATH,'//*[contains(@name, "T-Shirt - Green") or contains(@label, "T-Shirt - Green")]',)
    RED_TSHIRT_ITEM = (AppiumBy.XPATH,'//*[contains(@name, "T-Shirt - Red") or contains(@label, "T-Shirt - Red")]',)
    YELLOW_TSHIRT_ITEM = (AppiumBy.XPATH,'//*[contains(@name, "T-Shirt - Yellow") or contains(@label, "T-Shirt - Yellow")]',)
    
    #
    # Fleece
    #
    BLUE_FLEECE_ITEM = (AppiumBy.XPATH,'//*[contains(@name, "Fleece Jacket - Blue") or contains(@label, "Fleece Jacket - Blue")]',)
    BROWN_FLEECE_ITEM = (AppiumBy.XPATH,'//*[contains(@name, "Fleece Jacket - Brown") or contains(@label, "Fleece Jacket - Brown")]',)
    GREEN_FLEECE_ITEM = (AppiumBy.XPATH,'//*[contains(@name, "Fleece Jacket - Green") or contains(@label, "Fleece Jacket - Green")]',)
    GREY_FLEECE_ITEM = (AppiumBy.XPATH,'//*[contains(@name, "Fleece Jacket - Grey") or contains(@label, "Fleece Jacket - Grey")]',)
    PINK_FLEECE_ITEM = (AppiumBy.XPATH,'//*[contains(@name, "Fleece Jacket - Pink") or contains(@label, "Fleece Jacket - Pink")]',)
    RED_FLEECE_ITEM = (AppiumBy.XPATH,'//*[contains(@name, "Fleece Jacket - Red") or contains(@label, "Fleece Jacket - Red")]',)
    
    BIKE_LIGHT_ITEM = (AppiumBy.XPATH,'//*[contains(@name, "Bike Light") or contains(@label, "Bike Light")]',)
    ONESIE_ITEM = (AppiumBy.XPATH,'//*[contains(@name, "Onesie") or contains(@label, "Onesie")]',)
    
    SCROLL_CONTAINER = (AppiumBy.IOS_CLASS_CHAIN, "**/XCUIElementTypeScrollView[1]")
    SHOPPING_CART_ICON = (AppiumBy.XPATH,'//XCUIElementTypeButton[@name="Cart-tab-item"]')
    MORE_ICON = (AppiumBy.ACCESSIBILITY_ID,"More-tab-item")
    PRODUCTS_HEADER = (AppiumBy.XPATH,'//XCUIElementTypeStaticText[@name="title"]')
    PRODUCT_SORT_ICON = (AppiumBy.IOS_PREDICATE,'**/XCUIElementTypeStaticText[`name == "Button"`]')
    ASCENDING_BY_PRICE_OPTION = (AppiumBy.XPATH,'//XCUIElementTypeButton[@name="Price - Ascending"]')
    
    
    #
    # Select Product
    #

    ##########################################################################################
    # Backpacks
    #
    def select_black_backpack(self, max_swipes=30): 
        print("Scrolling down to find 'Sauce Labs Backpack - Black'")
        self.scroll_down_to_element(self.BLACK_BACKPACK_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Backpack - Black")
        self.click(self.BLACK_BACKPACK_ITEM)

    def select_green_backpack(self, timeout=30):
        print("Clicking on green backpack product")
        self.click(self.GREEN_BACKPACK_IMAGE)
        print("Clicked green backpack product")

    def select_orange_backpack(self, max_swipes=30): 
        print("Scrolling down to find 'Sauce Labs Backpack - Orange'")
        self.scroll_down_to_element(self.ORANGE_BACKPACK_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Backpack - Orange")
        self.click(self.ORANGE_BACKPACK_ITEM)

    def select_red_backpack(self, max_swipes=30): 
        print("Scrolling down to find 'Sauce Labs Backpack - Red'")
        self.scroll_down_to_element(self.RED_BACKPACK_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Backpack - Red")
        self.click(self.RED_BACKPACK_ITEM)

    def select_violet_backpack(self, max_swipes=30): 
        print("Scrolling down to find 'Sauce Labs Backpack - Violet'")
        self.scroll_down_to_element(self.VIOLET_BACKPACK_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Backpack - Violet")
        self.click(self.VIOLET_BACKPACK_ITEM)

    def select_yellow_backpack(self, max_swipes=30): 
        print("Scrolling down to find 'Sauce Labs Backpack - Yellow'")
        self.scroll_down_to_element(self.YELLOW_BACKPACK_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Backpack - Yellow")
        self.click(self.YELLOW_BACKPACK_ITEM)

    ###########################################################################################
    # T-Shirt
    #

    def select_black_tshirt(self, max_swipes=30):
        print("Scrolling down to find 'Sauce Labs Bolt T-Shirt - Black'")
        self.scroll_down_to_element(self.BLACK_TSHIRT_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Bolt T-Shirt - Black")
        self.click(self.BLACK_TSHIRT_ITEM)

    def select_blue_tshirt(self, max_swipes=30):
        print("Scrolling down to find 'Sauce Labs Bolt T-Shirt - Blue'")
        self.scroll_down_to_element(self.BLUE_TSHIRT_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Bolt T-Shirt - Blue")
        self.click(self.BLUE_TSHIRT_ITEM)
        
    def select_green_tshirt(self, max_swipes=30):
        print("Scrolling down to find 'Sauce Labs Bolt T-Shirt - Green'")
        self.scroll_down_to_element(self.GREEN_TSHIRT_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Bolt T-Shirt - Green")
        self.click(self.GREEN_TSHIRT_ITEM)

    def select_red_tshirt(self, max_swipes=30):
        print("Scrolling down to find 'Sauce Labs Bolt T-Shirt - Red'")
        self.scroll_down_to_element(self.RED_TSHIRT_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Bolt T-Shirt - Red")
        self.click(self.RED_TSHIRT_ITEM)

    def select_yellow_tshirt(self, max_swipes=30):
        print("Scrolling down to find 'Sauce Labs Bolt T-Shirt - Yellow'")
        self.scroll_down_to_element(self.YELLOW_TSHIRT_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Bolt T-Shirt - Yellow")
        self.click(self.YELLOW_TSHIRT_ITEM)
    
    ###########################################################################################
    # Fleece
    #

    def select_blue_fleece(self, max_swipes=30):
        print("Scrolling down to find 'Sauce Labs Fleece Jacket - Blue'")
        self.scroll_down_to_element(self.BLUE_FLEECE_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Fleece Jacket - Blue")
        self.click(self.BLUE_FLEECE_ITEM)

    def select_brown_fleece(self, max_swipes=30):
        print("Scrolling down to find 'Sauce Labs Fleece Jacket - Brown'")
        self.scroll_down_to_element(self.BROWN_FLEECE_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Fleece Jacket - Brown")
        self.click(self.BROWN_FLEECE_ITEM)

    def select_green_fleece(self, max_swipes=30):
        print("Scrolling down to find 'Sauce Labs Fleece Jacket - Green'")
        self.scroll_down_to_element(self.GREEN_FLEECE_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Fleece Jacket - Green")
        self.click(self.GREEN_FLEECE_ITEM)

    def select_grey_fleece(self, max_swipes=30):
        print("Scrolling down to find 'Sauce Labs Fleece Jacket - Grey'")
        self.scroll_down_to_element(self.GREY_FLEECE_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Fleece Jacket - Grey")
        self.click(self.GREY_FLEECE_ITEM)

    def select_pink_fleece(self, max_swipes=30):
        print("Scrolling down to find 'Sauce Labs Fleece Jacket - Pink'")
        self.scroll_down_to_element(self.PINK_FLEECE_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Fleece Jacket - Pink")
        self.click(self.PINK_FLEECE_ITEM)

    def select_red_fleece(self, max_swipes=30):
        print("Scrolling down to find 'Sauce Labs Fleece Jacket - Red'")
        self.scroll_down_to_element(self.RED_FLEECE_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Fleece Jacket - Red")
        self.click(self.RED_FLEECE_ITEM)

    #######################################################################################

    def select_bike_light(self, max_swipes=30):
        print("Scrolling down to find 'Sauce Labs Bike Light'")
        self.scroll_down_to_element(self.BIKE_LIGHT_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Bike Light'")
        self.click(self.BIKE_LIGHT_ITEM)

    def select_onesie(self, max_swipes=30):
        print("Scrolling down to find 'Sauce Labs Onesie'")
        self.scroll_down_to_element(self.ONESIE_ITEM, max_swipes=max_swipes)
        print("Clicking 'Sauce Labs Onesie'")
        self.click(self.ONESIE_ITEM)

    #
    # Click Misc Icons
    #

    def click_shopping_cart_icon(self, timeout=30):
        print("Clicking on shopping cart icon")
        self.click(self.SHOPPING_CART_ICON)
        print("Clicked on shopping cart icon")

    def click_more_icon(self, timeout=30):
        print("Will click on More icon")
        self.click(self.MORE_ICON)
        print("Clicked on More icon")

    def click_product_sort_icon(self, x, y, timeout=30):
        print("Will click on the Product sort icon using x,y coordinates")
        self.driver.execute_script("mobile: tap", {"x": x,"y": y})
        print("Clicked on the Product sort icon using x,y coordinates")

    def click_ascending_by_price_option(self, timeout=30):
        print("Will click on the ascending by price option")
        self.click(self.ASCENDING_BY_PRICE_OPTION)
        print("Clicked on the Ascending by Price option")

    #
    # Assertions
    #

    def sauce_labs_bolt_tshirt_visible(self, color, timeout=30):
        if color == "Black":
            print("Will check if the Sauce Labs Bolt Tshirt is visible")
            return self.is_visible(self.BLACK_TSHIRT_ITEM)
        if color == "Blue":
            print("Will check if the Sauce Labs Bolt Tshirt is visible")
            return self.is_visible(self.BLUE_TSHIRT_ITEM)
        if color == "Green":
            print("Will check if the Sauce Labs Bolt Tshirt is visible")
            return self.is_visible(self.GREEN_TSHIRT_ITEM)
        if color == "Red":
            print("Will check if the Sauce Labs Bolt Tshirt is visible")
            return self.is_visible(self.RED_TSHIRT_ITEM)        
        if color == "Yellow":
            print("Will check if the Sauce Labs Bolt Tshirt is visible")
            return self.is_visible(self.YELLOW_TSHIRT_ITEM)

    def products_header_visible(self, timeout=30):
        print("Will check if the Products header is visible")
        return self.is_visible(self.PRODUCTS_HEADER)

    #
    # Navigation / Scroll down through products
    #

    def scroll_down_to_element(self, locator, max_swipes=25):
        """Scrolls down on iOS, using smaller drags near the bottom to catch edge items."""
        size = self.driver.get_window_size()
        width = size["width"]
        height = size["height"]

        for attempt in range(max_swipes):
            for el in self.driver.find_elements(*locator):
                if el.is_displayed():
                    return el

            before_source = self.driver.page_source

            # Drag finger upward (from 75% down to 30% down) to move content up
            self.driver.execute_script(
                "mobile: dragFromToForDuration",
                {
                    "fromX": width * 0.5,
                    "fromY": height * 0.75,
                    "toX": width * 0.5,
                    "toY": height * 0.30,
                    "duration": 0.4,
                },
            )

            # If we stopped moving, try one gentle nudge from 60% to 35%
            after_source = self.driver.page_source
            if after_source == before_source:
                self.driver.execute_script(
                    "mobile: dragFromToForDuration",
                    {
                        "fromX": width * 0.5,
                        "fromY": height * 0.60,
                        "toX": width * 0.5,
                        "toY": height * 0.35,
                        "duration": 0.3,
                    },
                )
                for el in self.driver.find_elements(*locator):
                    if el.is_displayed():
                        return el
                if self.driver.page_source == after_source:
                    break

        raise TimeoutException(
            f"Could not find visible element at bottom for {locator} after {max_swipes} attempts."
        )