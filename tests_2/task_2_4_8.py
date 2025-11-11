from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time, math

link = "http://suninjuly.github.io/explicit_wait2.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)
    price = (EC.text_to_be_present_in_element((By.ID, "price"), "100"))
    WebDriverWait(browser, 15).until(price)
    button = browser.find_element(By.CSS_SELECTOR, "#book").click()

    def calc(x):
        return str(math.log(abs(12*math.sin(int(x)))))

    x_element = browser.find_element(By.CSS_SELECTOR, "#input_value")
    x = x_element.text
    y = calc(x)
    y = browser.find_element(By.CSS_SELECTOR, "[name=text]").send_keys(y)
    button = browser.find_element(By.CSS_SELECTOR, "#solve").click()

finally:
    time.sleep(15)
    browser.quit()
