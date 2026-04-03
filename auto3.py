from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

nik=Options()
nik.add_experimental_option("detach",True)
driver= webdriver.Chrome(service=Service(ChromeDriverManager().install()),options=nik)
driver.get("https://www.google.com/?zx=1773221132945&no_sw_cr=1")

driver.find_element(By.LINK_TEXT,'About').click()
# driver.find_element(By.PARTIAL_LINK_TEXT,'How').click()