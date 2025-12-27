from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time

driver=webdriver.Chrome()
driver.get("https://www.linkedin.com/top-content/")
#driver.implicitly_wait(10)
wait=WebDriverWait(driver,10)
#element=driver.find_element(By.ID,"//*[@id='main-content']/div/div[2]/div[1]/div[2]/div[1]/div[2]/a")
element=wait.until(EC.element_to_be_clickable((By.XPATH,"//*[@id='main-content']/div/div[2]/div[1]/div[2]/div[1]/div[2]/a")))

element.click()
time.sleep(3)
