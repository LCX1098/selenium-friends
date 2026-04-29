from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 打开新版百度首页
driver = webdriver.Chrome()
driver.get("https://www.baidu.com")

# 等待工具：最多等15秒，等元素完全加载
wait = WebDriverWait(driver, 15)

# ========== 新版百度 真实输入框定位 ==========
# 用你截图里的 id="chat-textarea" 精准定位
input_box = wait.until(
    EC.visibility_of_element_located(
        (By.XPATH, '//textarea[@id="chat-textarea"]')
    )
)

# 自动输入内容
input_box.send_keys("地推充电宝防骗指南")

# 定位"百度一下"按钮（你截图里的 id="chat-submit-button"）
submit_btn = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, '//button[@id="chat-submit-button"]')
    )
)

# 自动点击发送/搜索
submit_btn.click()

# 停留不闪退，手动关闭
input("搜索成功！按回车关闭浏览器")
driver.quit()