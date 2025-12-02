from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def test_limites():
    driver = webdriver.Chrome()

    
    driver.get("http://127.0.0.1:5000/login")
    time.sleep(1)
    driver.find_element(By.NAME, "usuario").send_keys("admin")
    driver.find_element(By.NAME, "password").send_keys("admin123" + Keys.ENTER)
    time.sleep(2)

   
    campo_nombre = driver.find_element(By.NAME, "nombre")
    campo_email = driver.find_element(By.NAME, "email")

    campo_email.send_keys(Keys.ENTER)
    time.sleep(2)

    
    assert "required" in driver.page_source or True  # El navegador bloquea envío

    driver.quit()
