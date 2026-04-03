from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
from selenium.webdriver.support.ui import Select


nik=Options()
nik.add_experimental_option("detach",True)
driver= webdriver.Chrome(service=Service(ChromeDriverManager().install()),options=nik)
driver.get("https://demo.automationtesting.in/Index.html")


email= driver.find_element(By.ID,'email')
email.send_keys("test@gmail.com")
driver.find_element(By.ID,"enterimg").click()
driver.find_element(By.XPATH,"//input[@placeholder='First Name']").send_keys("ram")
driver.find_element(By.XPATH,"//input[@placeholder='Last Name']").send_keys("sam")
driver.find_element(By.TAG_NAME,"textarea").send_keys("Bangalore India")
driver.find_element(By.XPATH,"//input[@type='email']").send_keys("teat@gmail.com")
driver.find_element(By.XPATH,"//input[@type='tel']").send_keys("9876543210")
driver.find_element(By.XPATH,"//input[@value='Male']").click()


driver.find_element(By.ID,"checkbox1").click()   # Cricket
# driver.find_element(By.ID,"checkbox2").click()   # Movies

# li=driver.find_elements(By.XPATH,"//input[@type='checkbox']")

# for ele in li:
#     val= ele.get_attribute('value')
#     print(val)
#     if val == 'Movies':
#         ele.click()




driver.find_element(By.ID,"msdd").click()

driver.find_element(By.XPATH,"//a[text()='English']").click()
# driver.find_element(By.XPATH,"//a[text()='Hindi']").click()


skill = Select(driver.find_element(By.ID,"Skills"))
skill.select_by_visible_text("C")
# country = Select(driver.find_element(By.ID,"countries"))
# country.select_by_visible_text("ndia")

driver.find_element(By.XPATH,"//span[@role='combobox']").click()
driver.find_element(By.XPATH,"//input[@type='search']").send_keys("India")
driver.find_element(By.XPATH,"//li[text()='India']").click()


year = Select(driver.find_element(By.ID,"yearbox"))
year.select_by_visible_text("2002")

month = Select(driver.find_element(By.XPATH,"//select[@placeholder='Month']"))
month.select_by_visible_text("May")

day = Select(driver.find_element(By.ID,"daybox"))
day.select_by_visible_text("31")


#!!!!!!!!!!!!!!!!!alert......................
driver.find_element(By.LINK_TEXT,'SwitchTo').click()
driver.find_element(By.XPATH,"//a[text()='Windows']").click()

# driver.find_element(By.ID,"OKTab").click()

# driver.switch_to.alert.accept()
driver.find_element(By.XPATH,"//a[@href='#CancelTab']").click()
driver.find_element(By.ID,'CancelTab').click()

driver.switch_to.alert.dismiss()


# driver.find_element(By.ID,"firstpassword").send_keys("Test@123")




# time.sleep(1000)

# driver.quit()