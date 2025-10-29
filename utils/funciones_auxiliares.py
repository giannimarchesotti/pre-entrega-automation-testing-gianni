# funciones_auxiliares.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Espera explícita para un elemento visible
def esperar_visible(driver, locator, timeout=10):
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(locator)
    )

# Función para hacer login en saucedemo.com
def login(driver, usuario, contrasena):
    driver.get("https://www.saucedemo.com/")
    esperar_visible(driver, (By.ID, "user-name")).send_keys(usuario)
    esperar_visible(driver, (By.ID, "password")).send_keys(contrasena)
    esperar_visible(driver, (By.ID, "login-button")).click()
