#因为京东很多数据都是动态储存的,因此要用selenium爬取
#在输入框输入手机,自动爬取所有手机的数据与图像

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import time

search_name="手机"
#初始化selenium函数
headers={"User-Agent":"Mozilla/5.0"}
chrome_options=Options()
chrome_options.add_argument('--headless')
chrome_options.add_argument('--disable-gpu')
browser=webdriver.Chrome(options=chrome_options)
browser.get("https://www.jd.com/")
browser.find_element(By.XPATH,'//div[@class="form"]/input').send_keys(search_name)
time.sleep(2)
browser.find_element(By.XPATH,'//div[@class="form"]/button').click
time.sleep(2)

#需要密码登录,然后需要滑块验证.滑块验证我还不会啊