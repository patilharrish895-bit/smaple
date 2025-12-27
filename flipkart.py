from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time
driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.flipkart.com/")

#driver.find_element(By.XPATH,"//a[@aria-label='Minutes']").click()
wait=WebDriverWait(driver,10)
elemet=wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(@title,'Next Slide')]")))
elemet.click()

time.sleep(2)
