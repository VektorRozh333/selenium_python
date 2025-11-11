from .base_page import BasePage
from selenium.webdriver.common.by import By


class Page_Object(BasePage):
    BUTTON_ADD_TO_BASKET = (By.CSS_SELECTOR, "button.btn-add-to-basket")
    PRODUCT_NAME = (By.CSS_SELECTOR, "h1")
    MESSAGE_PRODUCT_NAME = (By.CSS_SELECTOR, "#messages div:nth-child(1) strong")
    MESSAGE_BASKET_TOTAL = (By.CSS_SELECTOR, "#messages div:nth-child(3) strong")
    PRICE = (By.CSS_SELECTOR, ".product_main .price_color")

    def add_product_to_basket(self):
        self.browser.find_element(*self.BUTTON_ADD_TO_BASKET).click()

    def get_product_name(self):
        return self.browser.find_element(*self.PRODUCT_NAME).text

    def get_price(self):
        return self.browser.find_element(*self.PRICE).text
    
    def should_be_product_added(self, product_name):
        message_element = self.browser.find_element(*self.MESSAGE_PRODUCT_NAME)
        message_text = message_element.text
        assert product_name == message_text, \
            f"Expected product name '{product_name}' in message, but got '{message_text}'"

    def should_be_basket_total(self, price):
        message_element = self.browser.find_element(*self.MESSAGE_BASKET_TOTAL)
        message_text = message_element.text
        assert price == message_text, \
            f"Expected basket total '{price}', but got '{message_text}'"
        