from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time
driver=webdriver.Chrome()
driver.get("https://testautomationpractice.blogspot.com/")
time.sleep(3)

driver.find_element(By.XPATH,"//*[@id='name']").send_keys("Harish")
driver.find_element(By.XPATH,"//*[@id='email']").send_keys("Harish@123.com")
driver.find_element(By.XPATH,"//*[@id='phone']").send_keys("123445678")
#driver.find_elmeent(By.XPATH,"//*[@id='textarea']").send_keys("hahajja")
driver.find_element(By.XPATH,"//*[@id='textarea']").send_keys("Hanjajajaj")
driver.find_element(By.XPATH,"//*[@id='male']").click()
l=["monday","tuesday","wednesday","thursday","friday","saturday","sunday"]

driver.find_element(By.XPATH,"//*[@value='monday']").click()
driver.find_element(By.XPATH,"//*[@value='tuesday']").click()
driver.find_element(By.XPATH,"//*[@value='friday']").click()

driver.find_element(By.XPATH,"//*[@id='country']/option[@value='japan']").click()
driver.find_element(By.XPATH,"//*[@id='colors']/option[3]").click()
wait=WebDriverWait(driver,10)
element=wait.until(EC.element_to_be_clickable((By.XPATH,"//*[@id='animals']/option[3]")))
element.click()
driver.find_element(By.XPATH,"//*[@id='datepicker']").click()

for i in range(5):
    driver.find_element(By.XPATH,"//*[@id='ui-datepicker-div']/div[1]/a/span[1]").click()
driver.find_element(By.XPATH,"//*[@id='ui-datepicker-div']/table/tbody/tr[3]/td[5]/a").click()

driver.find_element(By.XPATH,"//*[@id='txtDate']")
driver.find_element(By.XPATH,"//*[@id='ui-datepicker-div]/table/tbody/tr[4]/td[5]/a").click()

time.sleep(4)