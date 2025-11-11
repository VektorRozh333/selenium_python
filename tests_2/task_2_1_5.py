from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

try:
    link = " https://SunInJuly.github.io/execute_script.html"
    browser = webdriver.Chrome()
    browser.get(link)

    def calc(x):
        return str(math.log(abs(12*math.sin(int(x)))))

    x_element = browser.find_element(By.CSS_SELECTOR, "#input_value")
    x = x_element.text
    y = calc(x)
    y = browser.find_element(By.CSS_SELECTOR, "#answer").send_keys(y)
    browser.execute_script("window.scrollBy(0, 200);")
    options1 = browser.find_element(By.CSS_SELECTOR, "[type='checkbox']").click()
    options2 = browser.find_element(By.CSS_SELECTOR, "[id='robotsRule']").click()
    button2 = browser.find_element(By.CSS_SELECTOR, "button.btn").click()
    


finally:
    # успеваем скопировать код за 30 секунд
    time.sleep(30)
    # закрываем браузер после всех манипуляций
    browser.quit()
