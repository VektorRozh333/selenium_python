import pytest
from selenium import webdriver
from .pages.product_page import Page_Object

@pytest.mark.parametrize('link', ["http://selenium1py.pythonanywhere.com/catalogue/the-shellcoders-handbook_209/?promo=newYear"])
def test_guest_can_add_product_to_basket(browser, link):
    # ваша реализация теста
    browser = webdriver.Chrome()
    page = Page_Object(browser, link)
    page.open()

    product_name = page.get_product_name()
    product_price = page.get_price()

    page.add_product_to_basket()
    page.solve_quiz_and_get_code()

    page.should_be_product_added(product_name)

    page.should_be_basket_total(product_price)

    browser.quit()
