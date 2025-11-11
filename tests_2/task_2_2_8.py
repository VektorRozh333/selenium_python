from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os
    
link = " http://suninjuly.github.io/file_input.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)


    current_dir = os.path.abspath(os.path.dirname(__file__))
    input1 = browser.find_element(By.CSS_SELECTOR, "[name=firstname]").send_keys("Ivan")
    input2 = browser.find_element(By.CSS_SELECTOR, "[name=lastname]").send_keys("Petrov")
    input3 = browser.find_element(By.CSS_SELECTOR, "[name=email]").send_keys("a@a.ru")
    element = browser.find_element(By.CSS_SELECTOR, "[name=file]").send_keys(current_dir)
    button = browser.find_element(By.CSS_SELECTOR, "button.btn").click()

finally:
    # успеваем скопировать код за 30 секунд
    time.sleep(30)
    # закрываем браузер после всех манипуляций
    browser.quit()
