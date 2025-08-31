from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

users = ["problem_user", "performance_glitch_user", "error_user", "visual_user"]

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

for user in users:
    driver.get("https://www.saucedemo.com/")

    username = driver.find_element(By.ID, "user-name")
    username.clear()
    username.send_keys(user)

    password = driver.find_element(By.ID, "password")
    password.clear()
    password.send_keys("secret_sauce")

    login_btn = driver.find_element(By.ID, "login-button")
    login_btn.click()

    time.sleep(2)

    current_url = driver.current_url
    if "inventory" in current_url:
        print(user, "успешно вошел")

        # открываем бургер-меню чтобы выйти из данного профиля
        driver.find_element(By.ID, "react-burger-menu-btn").click()

        try:
            # ждём,до тех пор пока logout станет кликабельной
            logout_btn = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
            )
            logout_btn.click()
            time.sleep(1)
        except:
            print("Не удалось разлогиниться для", user)

    else:
        print("Ошибка входа для", user)

driver.quit()
