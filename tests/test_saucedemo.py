# test_saucedemo.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from utils.funciones_auxiliares import login, esperar_visible

# Fixture para abrir y cerrar el navegador
@pytest.fixture
def driver():
    driver = webdriver.Chrome()  # Usa el chromedriver que descargaste
    driver.maximize_window()
    yield driver
    driver.quit()

# Test 1: login exitoso
def test_login_exitoso(driver):
    login(driver, "standard_user", "secret_sauce")
    
    # Validar URL y título
    assert "inventory.html" in driver.current_url
    titulo = esperar_visible(driver, (By.CLASS_NAME, "title")).text
    assert titulo == "Products"

# Test 2: navegación y verificación de inventario
def test_navegacion_inventario(driver):
    login(driver, "standard_user", "secret_sauce")
    
    titulo = esperar_visible(driver, (By.CLASS_NAME, "title")).text
    assert titulo == "Products"

    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(productos) > 0

    primer_producto = productos[0]
    nombre = primer_producto.find_element(By.CLASS_NAME, "inventory_item_name").text
    precio = primer_producto.find_element(By.CLASS_NAME, "inventory_item_price").text
    print(f"Primer producto: {nombre} - {precio}")

# Test 3: agregar producto al carrito
def test_agregar_producto_carrito(driver):
    login(driver, "standard_user", "secret_sauce")

    primer_producto_btn = esperar_visible(driver, (By.CLASS_NAME, "btn_inventory"))
    primer_producto_btn.click()

    contador = esperar_visible(driver, (By.CLASS_NAME, "shopping_cart_badge")).text
    assert contador == "1"

    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    producto_carrito = esperar_visible(driver, (By.CLASS_NAME, "cart_item"))
    assert producto_carrito is not None
