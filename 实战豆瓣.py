from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = webdriver.ChromeOptions()

# 关键：去掉被识别的标记
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)
options.add_argument("--disable-blink-features=AutomationControlled")

driver = webdriver.Chrome(options=options)# 前面这些都是为了躲避检测


# 现在去打开豆瓣就不会提示了
driver.get("https://www.douban.com")
wait=WebDriverWait(driver,10)
##submit_btn=wait.until(
    #EC.element_to_be_clickable( (By.XPATH, '//*[@id="anony-nav"]/div[1]/ul/li[2]/a') )
#)
#submit_btn.click()

#input("成功")
title=driver.title
print(title)
driver.quit()


##EC.presence_of_element_located( (By.ID, "xxx") ) #等待元素出现的条件

#EC.element_to_be_clickable( (By.XPATH, "xxx") ) #等待元素可点击的条件