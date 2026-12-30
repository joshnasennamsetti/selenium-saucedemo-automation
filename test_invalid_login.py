from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.saucedemo.com/")
time.sleep(2)

driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("wrong_password")
driver.find_element(By.ID, "login-button").click()

time.sleep(2)

error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
print("Error Message:", error)

if "Username and password do not match" in error:
    print("INVALID LOGIN TEST PASSED")
else:
    print("INVALID LOGIN TEST FAILED")

time.sleep(3)
driver.quit()