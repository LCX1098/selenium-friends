from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 初始化浏览器
web = Chrome()

# 打开豆瓣电影排行榜
web.get("https://movie.douban.com/chart")

# 显式等待：等待元素加载完成，避免报错
wait = WebDriverWait(web, 10)

# 正确写法：用 By.XPATH 定位，相对路径 + 文本定位
# 定位导航栏的「排行榜」按钮并点击
rank_btn = wait.until(EC.element_to_be_clickable(
    (By.XPATH, '//*[@id="db-nav-movie"]//a[text()="排行榜"]')
))
rank_btn.click()

# （可选）提取电影信息示例
# 等待电影列表加载
movies = wait.until(EC.presence_of_all_elements_located(
    (By.XPATH, '//div[@class="item"]')
))

# 打印前5部电影的名称和评分
for movie in movies[:5]:
    name = movie.find_element(By.XPATH, './/a[@class="title-text"]').text
    rate = movie.find_element(By.XPATH, './/span[@class="rating_nums"]').text
    print(f"电影：{name}，评分：{rate}")

# 关闭浏览器
# web.quit()