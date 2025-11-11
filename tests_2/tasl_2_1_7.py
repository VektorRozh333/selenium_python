from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

try:
    link = " http://suninjuly.github.io/get_attribute.html"
    browser = webdriver.Chrome()
    browser.get(link)

    def calc(x):
        return str(math.log(abs(12*math.sin(int(x)))))

    x_element = browser.find_element(By.CSS_SELECTOR, "#treasure")
    x = x_element.get_attribute('valuex')
    y = calc(x)
    y = browser.find_element(By.CSS_SELECTOR, "#answer").send_keys(y)
    options1 = browser.find_element(By.CSS_SELECTOR, "[type='checkbox']").click()
    options2 = browser.find_element(By.CSS_SELECTOR, "[id='robotsRule']").click()
    button = browser.find_element(By.CSS_SELECTOR, "button.btn").click()

finally:
    # успеваем скопировать код за 30 секунд
    time.sleep(30)
    # закрываем браузер после всех манипуляций
    browser.quit()
