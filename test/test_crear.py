from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def test_crear():
    driver = webdriver.Chrome()

  
    driver.get("http://127.0.0.1:5000/login")
    time.sleep(2)
    driver.find_element(By.NAME, "usuario").send_keys("admin")
    driver.find_element(By.NAME, "password").send_keys("admin123" + Keys.ENTER)
    time.sleep(2)

   
    driver.find_element(By.NAME, "nombre").send_keys("Juan Perez")
    driver.find_element(By.NAME, "email").send_keys("juan@example.com" + Keys.ENTER)
    time.sleep(3)

   
    page = driver.page_source
    assert "Juan Perez" in page
    assert "juan@example.com" in page

    driver.quit()
