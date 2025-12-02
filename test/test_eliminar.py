from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_eliminar():
    driver = webdriver.Chrome()

 
    driver.get("http://127.0.0.1:5000/login")
    time.sleep(2)
    driver.find_element(By.NAME, "usuario").send_keys("admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.NAME, "password").submit()
    time.sleep(2)

 
    tabla_antes = driver.page_source

  
    driver.find_element(By.LINK_TEXT, "Eliminar").click()
    time.sleep(2)

    tabla_despues = driver.page_source

    
    assert tabla_antes != tabla_despues

    driver.quit()
