#想要实现的功能.读取id表格,获取其中5个id,爬取它们最新的两条视频,并下载下来

import csv,random
filename = '01-Ins/wavestealer_foilclub_follow_list.csv'
import pandas as pd
import numpy as np
import os,time,re
import requests,datetime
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
                #time.sleep(5)
                urls=[]
                for url in urllist:
                     url2=url.get_attribute('href')
                     urls.append(url2)
                
                break
            except StaleElementReferenceException:#这个捕获异常很有用,也是一定要写的
                attemps+=1
                print('页面已刷新,再尝试一遍!')
        
        url=[]
        for u in urls:
                #还是正则表达式香,一行代码就匹配出来了
                k=re.match('^https://www.instagram.com/reel/(\S+)/',u)
                if k:
                        url.append(k[0])
        
        for u in url:
                print(u)
            
        return url
 
 #根据传入URL地址 下载对应视频
def get_video(download_url):
        headers={
                'Cookie':'mid=ZbRZhwAEAAHX-ExEza_59YivKM5h; ig_did=16EFEECF-FE51-4047-9654-274FD4EBCE3C; ig_nrcb=1; datr=g1m0ZUXzMHLwgKxdTbr3AdQ9; csrftoken=Jh48kMEjk6XfshwBI0LbxhEbKloneeYv; ds_user_id=55013994038; ps_n=0; ps_l=0; shbid="5028\05455013994038\0541739167443:01f7e7afc087e5cc9f1c6e0b047557f37b0e57dcf527a3d07c7c961ee3d07669fb870a8d"; shbts="1707631443\05455013994038\0541739167443:01f7dbc909479a4fab292fdd220fbcabad7ed61a184359c2f2709b3500e1e45574ebbbaa"; sessionid=55013994038%3AOjQqJci07n0Cj7%3A25%3AAYcyzTt1YiDE9-PSQuLLyQldZyLc1Vnq9ANST7aSyw; rur="EAG\05455013994038\0541739172015:01f7e5ee55598bb3fe47b5492c8ee526f4d6c73368f38163f2c3feb2f8a926f1bf831e06"',
                'Dpr':'2',
                'Referer':'https://www.instagram.com/p/C3LTzqzPgSL/',
                'Sec-Ch-Prefers-Color-Scheme':'dark',
                'Sec-Ch-Ua':'"Not A(Brand";v="99", "Google Chrome";v="121", "Chromium";v="121"',
                'Sec-Ch-Ua-Full-Version-List':'"Not A(Brand";v="99.0.0.0", "Google Chrome";v="121.0.6167.85", "Chromium";v="121.0.6167.85"',
                'Sec-Ch-Ua-Mobile':'?0',
                'Sec-Ch-Ua-Model':'""',
                'Sec-Ch-Ua-Platform':'"macOS"',
                'Sec-Ch-Ua-Platform-Version':'"13.5.0"',
                'Sec-Fetch-Dest':'empty',
                'Sec-Fetch-Mode':'cors',
                'Sec-Fetch-Site':'same-origin',
                'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36',
                'Viewport-Width':'794',
                }
        cookies={
                'rur':'"EAG\05455013994038\0541739172505:01f7d87a095b01d69caff5d8ed0284a4a97407dbc7d006407edfb9eaef7c051b886b3b72"',
                'sessionid':'55013994038%3AOjQqJci07n0Cj7%3A25%3AAYcyzTt1YiDE9-PSQuLLyQldZyLc1Vnq9ANST7aSyw',
                'ps_n':'0',
                'ds_user_id':'55013994038',
                'csrftoken':'Jh48kMEjk6XfshwBI0LbxhEbKloneeYv',
                'shbid':'"5028\05455013994038\0541739167443:01f7e7afc087e5cc9f1c6e0b047557f37b0e57dcf527a3d07c7c961ee3d07669fb870a8d"',
                'datr':'g1m0ZUXzMHLwgKxdTbr3AdQ9',
                'ig_did':'16EFEECF-FE51-4047-9654-274FD4EBCE3C',
                'shbts':'"1707631443\05455013994038\0541739167443:01f7dbc909479a4fab292fdd220fbcabad7ed61a184359c2f2709b3500e1e45574ebbbaa"',
                'ps_l':'0',
                'ig_nrcb':'1',
                'mid':'ZbRZhwAEAAHX-ExEza_59YivKM5h',
                }
        proxies={'https':'http://127.0.0.1:58591'}
        key_word=download_url.split('/')[-2]
        params={'query_hash':'55a3c4bad29e4e20c20ff4cdfd80f5b4',
                'variables':'{"shortcode":"'+key_word+'"}',
                }
        
        path='Grab_Stuff/01-Ins/Ins_video/used_download_address.csv'
        #打开文件,读取里面的信息
        datas=pd.read_csv('Grab_Stuff/01-Ins/Ins_video/used_download_address.csv')
        download_continue=True
        l=len(datas)-1
        #循环遍历dataframe的值,判断是否有重复部分
        for i in range(l):
            if datas['视频下载地址后缀'][i]==key_word:
                print('已下载过,请勿重复下载!')
                download_continue=False
                break
        #如果判断出视频已下载过,则后面不执行
        if download_continue:
            response=requests.get('https://www.instagram.com/graphql/query',params=params,headers=headers,cookies=cookies,proxies=proxies)
            text=response.json()
            video_url=text.get('data').get('shortcode_media').get('video_url')
            pic_url=text.get('data').get('shortcode_media').get('display_resources')[-1].get('src')
            pic_height=text.get('data').get('shortcode_media').get('display_resources')[-1].get('config_height')
            pic_width=text.get('data').get('shortcode_media').get('display_resources')[-1].get('config_width')
            video_text=text.get('data').get('shortcode_media').get('edge_media_to_caption').get('edges')[0].get('node').get('text')
            owner=text.get('data').get('shortcode_media').get('owner').get('full_name')           
            #获取视频发布时间戳
            timestamp=text.get('data').get('shortcode_media').get('taken_at_timestamp')
            localtime = time.localtime(timestamp)
            video_time=time.strftime("%Y-%m-%d_%H%M%S",localtime)
            #获取电脑当前时间
            computer_current_time=datetime.datetime.now()
            computer_current_time=str(computer_current_time).replace(' ','-').split('.')[0]
            #设置下载路径
            download_path='Grab_Stuff/01-Ins/Ins_video/'+computer_current_time+owner+str(video_time).split('_')[0]
            #获取video_url的二进制内容 因为文件写入需要是二进制的
            video_content=requests.get(url=video_url,headers=headers,cookies=cookies,proxies=proxies).content
            #判断当前根目录存不存在，不存在就建立一个
            if not os.path.exists('Grab_Stuff/01-Ins/Ins_video'):
                os.mkdir('Scrab_Stuff/01-Ins/Ins_video')
            with open(download_path+'.mp4',mode='wb') as f:
                f.write(video_content)
            #获取picture_url的二进制内容 因为文件写入需要是二进制的
            picture_content=requests.get(url=pic_url,headers=headers,cookies=cookies,proxies=proxies).content
            with open(download_path+'.jpg',mode='wb') as f:
                f.write(picture_content)
            print(f'{owner}的视频及图片下载完成!')
            #打开csv文件 写入已下载的地址后缀
            f=open(path,'a+',encoding='utf-8',newline="")
            csv_echo=csv.writer(f)
            csv_echo.writerow([key_word])
            f.close()
            print(f'{key_word}地址后缀写入完毕!')

#打开装有ins用户ID的数据源
df = pd.read_csv('/Users/linzhiying/xiaoyupractice/Grab_Stuff/01-Ins/wavestealer_foilclub_follow_list.csv')
print('==============',type(df['粉丝数'][0]),len(df))
#获取每个ID的粉丝数,转化为list
fans_num=df['粉丝数'].to_list()
#对列表进行降序排列
result = sorted(fans_num, reverse=True)
print(result)
#id的值越小 粉丝数越多,所以i=0时,指的是粉丝数在数据源中排名第一
i=0
#查询列"粉丝数"中等于maxnum的行所在的位置
row_indexes = np.where(df['粉丝数'].values == result[i])[0]
print(f'\n列"粉丝数"中等于{result[i]}的行所在的位置为：{row_indexes}')
target_id=df['用户名'][row_indexes].values
print(f'粉丝数排第{i+1},粉丝数为{result[i]}的用户ID为{target_id[0]}')
'''获取该ID下最新12个视频中目前点赞数最高的那个视频'''
#先获取该ID下最新的12个URL地址
for urlaa in from_id_get_urls(target_id[0]):
      get_video(urlaa)
      time.sleep(random.random())

