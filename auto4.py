from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
from selenium.webdriver.support.ui import Select

# !!!!!!!!!!!!!!!!!!!alert................

nik=Options()
nik.add_experimental_option("detach",True)
driver= webdriver.Chrome(service=Service(ChromeDriverManager().install()),options=nik)
driver.get("https://demo.automationtesting.in/Alerts.html")

driver.find_element(By.ID,"OKTab").click()

driver.switch_to.alert.accept()
