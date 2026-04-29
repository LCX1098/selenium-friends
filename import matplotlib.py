from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.get("https://www.baidu.com")
time.sleep(2)

# 最新百度 真正可用的搜索框（通过可见性+类名定位）
search_box = driver.find_element(By.CSS_SELECTOR, "input.s_ipt")
search_box.send_keys("地推充电宝防骗")
search_box.send_keys(Keys.ENTER)

# 停留不闪退
input("搜索成功！按回车关闭")
driver.quit()