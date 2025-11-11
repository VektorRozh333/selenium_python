import time
import math
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

LOGIN = "nikolamoor3@gmail.com"
PASSWORD = "Rakrak007227!"

links = [
    "https://stepik.org/lesson/236895/step/1",
    "https://stepik.org/lesson/236896/step/1",
    "https://stepik.org/lesson/236897/step/1",
    "https://stepik.org/lesson/236898/step/1",
    "https://stepik.org/lesson/236899/step/1",
    "https://stepik.org/lesson/236903/step/1",
    "https://stepik.org/lesson/236904/step/1",
    "https://stepik.org/lesson/236905/step/1",
]


@pytest.fixture(scope="function")
def browser():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


class TestStepikAlienMessages:
    collected_parts = []  # список кусочков фразы

    @pytest.mark.parametrize('link', links)
    def test_alien_messages(self, browser, link):
        max_retries = 3
        feedback_text = ""

        for attempt in range(max_retries):
            browser.get(link)

            # Попытка авторизации
            try:
                login_button = WebDriverWait(browser, 5).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "a.navbar__auth_login"))
                )
                login_button.click()

                email_input = WebDriverWait(browser, 10).until(
                    EC.visibility_of_element_located((By.ID, "id_login_email"))
                )
                password_input = browser.find_element(By.ID, "id_login_password")

                email_input.clear()
                email_input.send_keys(LOGIN)
                password_input.clear()
                password_input.send_keys(PASSWORD)

                submit_button = browser.find_element(By.CSS_SELECTOR, "button.sign-form__btn")
                submit_button.click()

                # Ждём пока окно авторизации исчезнет
                WebDriverWait(browser, 10).until(
                    EC.invisibility_of_element_located((By.ID, "id_login_email"))
                )

                browser.get(link)  # Перезагружаем страницу после входа
            except Exception:
                # Уже авторизованы
                pass

            textarea = WebDriverWait(browser, 15).until(
                EC.element_to_be_clickable((By.TAG_NAME, "textarea"))
            )
            textarea.clear()

            # Ответ
            answer = str(math.log(int(time.time())))
            textarea.send_keys(answer)

            submit_button = WebDriverWait(browser, 15).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "button.submit-submission"))
            )
            submit_button.click()

            feedback = WebDriverWait(browser, 15).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, ".smart-hints__hint"))
            )
            feedback_text = feedback.text.strip()

            if feedback_text == "Correct!":
                return  # успех, тест пройден

            if "Срок действия кода истек" in feedback_text:
                print(f"Попытка {attempt + 1} - код устарел, повторяем...")
                time.sleep(1)
                continue  # ещё раз пробуем

            # Если это часть послания — сохраняем её
            self.collected_parts.append(feedback_text)
            print(f"Найден кусочек: {feedback_text}")
            break  # выходим из цикла попыток
# падаем специально, чтобы pytest отметил тест как упавший
        assert feedback_text == "Correct!", (
            f"Ошибка на {link}. Получено: '{feedback_text}'"
        )

    @pytest.fixture(scope="session", autouse=True)
    def print_final_message(request):
        # хук, выполняется в конце тестов
        yield
        final_message = " ".join(TestStepikAlienMessages.collected_parts)
        print("\n\n===== Итоговое сообщение =====")
        print(final_message)
        print("=============================\n")