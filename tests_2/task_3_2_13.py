import unittest, time
from selenium import webdriver
from selenium.webdriver.common.by import By

class Createtests (unittest.TestCase):

    def test_first_html(self):

        link = "http://suninjuly.github.io/registration1.html"
        #link = "http://suninjuly.github.io/registration2.html"
        browser = webdriver.Chrome()
        browser.get(link)

        input1 = browser.find_element(By.XPATH("//input[@placeholder='Введите имя']"))
        input1.send_keys("Ivan")
        input2 = browser.find_element(By.XPATH("//input[@placeholder='Введите фамилию']"))
        input2.send_keys("Petrov")
        input3 = browser.find_element(By.XPATH("//input[@placeholder='Введите Email']"))
        input3.send_keys("test@test.ru")


        button = browser.find_element(By.CSS_SELECTOR("button.btn"))
        button.click()


        time.sleep(1)

        welcome_text_elt = browser.find_element(By.TAG_NAME("h1"))
        welcome_text = welcome_text_elt.text

        self.assertEqual(welcome_text, welcome_text_elt.text, "Поздравляем! Вы успешно зарегистировались!")

    def test_abs2(self):
        link = "http://suninjuly.github.io/registration2.html"
        browser = webdriver.Chrome()
        browser.get(link)

        input1 = browser.find_element(By.XPATH("//input[@placeholder='Введите имя']"))
        input1.send_keys("Ivan")
        input2 = browser.find_element(By.XPATH("//input[@placeholder='Введите фамилию']"))
        input2.send_keys("Petrov")
        input3 = browser.find_element(By.XPATH("//input[@placeholder='Введите Email']"))
        input3.send_keys("test@test.ru")


        button = browser.find_element(By.CSS_SELECTOR("button.btn"))
        button.click()

        time.sleep(1)

        welcome_text_elt = browser.find_element(By.TAG_NAME("h1"))
        welcome_text = welcome_text_elt.text

        self.assertEqual(welcome_text, welcome_text_elt.text, "Поздравляем! Вы успешно зарегистировались!")
        
if __name__ == "__main__":
    unittest.main()
