from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()


driver.get("http://127.0.0.1:5000/login")
time.sleep(2)

driver.find_element(By.NAME, "usuario").send_keys("admin")
driver.find_element(By.NAME, "password").send_keys("admin123" + Keys.ENTER)
time.sleep(2)


driver.find_element(By.NAME, "nombre").send_keys("Eliminar User")
driver.find_element(By.NAME, "email").send_keys("delete@example.com" + Keys.ENTER)
time.sleep(2)


boton_eliminar = driver.find_element(By.LINK_TEXT, "Eliminar")
boton_eliminar.click()

time.sleep(2)


page = driver.page_source

if "Eliminar User" not in page and "delete@example.com" not in page:
    print("ELIMINACIÓN EXITOSA — PRUEBA SUPERADA ✔")
else:
    print("ERROR AL ELIMINAR — PRUEBA FALLIDA ❌")

driver.quit()
