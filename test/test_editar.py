from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def test_editar():
    driver = webdriver.Chrome()

    
    driver.get("http://127.0.0.1:5000/login")
    time.sleep(2)
    driver.find_element(By.NAME, "usuario").send_keys("admin")
    driver.find_element(By.NAME, "password").send_keys("admin123" + Keys.ENTER)
    time.sleep(2)

   
    driver.find_element(By.LINK_TEXT, "Editar").click()
    time.sleep(2)

   
    campo_nombre = driver.find_element(By.NAME, "nombre")
    campo_nombre.clear()
    campo_nombre.send_keys("Nombre Editado")

    campo_email = driver.find_element(By.NAME, "email")
    campo_email.clear()
    campo_email.send_keys("editado@example.com" + Keys.ENTER)
    time.sleep(3)

 
    page = driver.page_source
    assert "Nombre Editado" in page
    assert "editado@example.com" in page

    driver.quit()
