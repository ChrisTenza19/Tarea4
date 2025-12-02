from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()

driver.get("http://127.0.0.1:5000/login")
time.sleep(2)

driver.find_element(By.NAME, "usuario").send_keys("usuario_malo")
driver.find_element(By.NAME, "password").send_keys("clave_incorrecta" + Keys.ENTER)

time.sleep(2)

page = driver.page_source

if "Credenciales incorrectas" in page:
    print("PRUEBA NEGATIVA EXITOSA — SISTEMA BLOQUEA ACCESO ✔")
else:
    print("PRUEBA NEGATIVA FALLIDA ❌")

driver.quit()
