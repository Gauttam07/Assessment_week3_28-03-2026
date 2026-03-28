from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

driver = webdriver.Chrome()
driver.get("https://www.vogue.in/")
driver.maximize_window()
sleep(3)

# Click Shopping
driver.find_element(By.XPATH, "//a[text()='Shopping']").click()
sleep(3)

# Scroll and click product
scroll = driver.find_element(By.XPATH, '//img[@class="ResponsiveImageContainer-dkeESL cQPiWi responsive-image__image"]')
driver.execute_script("arguments[0].scrollIntoView();", scroll)
sleep(2)
product=driver.find_element(By.XPATH, '//span[text()="Heirra"]').click()
sleep(3)

# Switch to new tab
tabs = driver.window_handles
driver.switch_to.window(tabs[1])

# Get name and price
name = driver.find_element(By.TAG_NAME, "h1").text
price = driver.find_element(By.XPATH, '//span[@class="money buckscc-money"]').text

print({name: price})