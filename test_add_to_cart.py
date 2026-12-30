from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.saucedemo.com/")
time.sleep(2)

driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()
time.sleep(2)

driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
time.sleep(1)

cart_count = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
print("Cart Count:", cart_count)

if cart_count == "1":
    print("ADD TO CART TEST PASSED")
else:
    print("ADD TO CART TEST FAILED")

time.sleep(3)
driver.quit()