
import os,time
import re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException

#根据id获取URL地址 返回用户主页的前10-12条地址url
def from_id_get_urls(id):     
        #先携带本地缓存登录
        target=f'https://www.instagram.com/{id}/'
        attemps=0
        while attemps<2:
            try:
                chromeOptions = webdriver.ChromeOptions()
                #把本地路径中存储的账号密码传入程序
                chromeOptions.add_argument(r"user-data-dir=/Users/linzhiying/Library/Application Support/Google/Chrome/Default")
                #防止网站发现我们使用模拟器
                chromeOptions.add_experimental_option('excludeSwitches', ['enable-automation'])   
                #chromeOptions.add_argument('lang=zh_CN.UTF-8')
                #不显示浏览器操作 加了这段就超时报错
                #chromeOptions.add_argument('headless')
                browser = webdriver.Chrome(options=chromeOptions)
                browser.get(target)  
                #这是隐性等待,很有用
                browser.implicitly_wait(30)
                #time.sleep(5)
                urllist=browser.find_elements(By.TAG_NAME,'a')
                break
            except StaleElementReferenceException:
                attemps+=1
                print('页面已刷新,再尝试一遍!')
        
        #time.sleep(5)
        urls=[]
        for url in urllist:
                url2=url.get_attribute('href')
                urls.append(url2)
        url=[]
        for u in urls:
                #还是正则表达式香,一行代码就匹配出来了
                k=re.match('^https://www.instagram.com/reel/(\S+)/',u)
                if k:
                        url.append(k[0])
        for u in url:
                print(u)
            
        return url


from_id_get_urls('foilmt')

#小结-误打误撞抓取到了URL地址,直接通过标签为a粗暴抓取,返回的urllist里面的东西根本看不懂,
#但是直接用.get_attribute('href')方法,然后就直接抓取到了,但是好像是把所有的URL地址都抓取下来了
#不够精准