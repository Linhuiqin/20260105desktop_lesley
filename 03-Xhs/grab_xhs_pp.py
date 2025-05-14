#练习一下


#根据给定的URL获取页面信息,返回html
def get_html(url_3):
     cookies={'unique_cookie':'U_v3vlehj6lq1zl2afe10d39hvv20lrrupro2*11',
            'login_username':'fang85721858460',
            'new_loginid':'128981123',
            '__utmt_t1':'1',
            'csrfToken':'cpY9WdIXp_5a63vXeLKxkWIQ',	
            '__utmt_t0':'1',
            '__utmt_t2':'1',
            'sfut':'1319AF2386D1E7FE2F81652A45044B08B5986515EDCA367A604F7B16642D5FDD71312B2570FC724A2F94F514AB0CEFBD8C41A18FD01F3858117E8D1503717C09812134EFC54C0D1A7F0ABB060CEDBD227882098813AFA27B23B876E545A1CC51',
            'token':'7463b1140b294d6abfe4beba546e05f3',
            '__utmz':'147393320.1706141138.2.2.utmcsr=search.fang.com|utmccn=(referral)|utmcmd=referral|utmcct=/',
            '__utma':'147393320.511598061.1706104755.1706104755.1706141138.2',
            '__utmc':'147393320',
            '__utmb':'147393320.8.10.1706141138',
            'g_sourcepage':'esf_fy%5Elb_pc',
            'city':'hn',
            'global_cookie':'v3vlehj6lq1zl2afe10d39hvv20lrrupro2',
            }
     #headers={'user-agent':'Mozilla/5.0'}
     headers = {
            'authority': 's.weibo.com',
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
            'referer': 'https://s.weibo.com/weibo?q=%23%E6%96%B0%E9%97%BB%E5%AD%A6%E6%95%99%E6%8E%88%E6%80%92%E6%80%BC%E5%BC%A0%E9%9B%AA%E5%B3%B0%23&nodup=1',
            'sec-ch-ua': '"Chromium";v="116", "Not)A;Brand";v="24", "Microsoft Edge";v="116"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'document',
            'sec-fetch-mode': 'navigate',
            'sec-fetch-site': 'same-origin',
            'sec-fetch-user': '?1',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36 Edg/116.0.1938.69',
            }#获取这个地址里的信息请求头很重要
     response=requests.get(url_3,cookies=cookies,headers=headers)
     if response.status_code==200:
        html=response.text
        #print(html)
     else:
        print('response.status_code=======================',response.status_code)
     return html
#通过html文档获取该页评论,地址
import re
def get_text(html):
   soup=BeautifulSoup(html,"html.parser") 
   video_tag=soup.findAll('url')
   print(video_tag,'/n',soup)

import requests
from bs4 import BeautifulSoup
url='https://www.xiaohongshu.com/explore/66f2862f000000001a02175c?xsec_token=ABT39VdIT1v2DHcQHD75pavJGGYHE-yNWNnN5hJMg9vTk=&xsec_source=pc_collect'
get_text(get_html(url))#打印出来的有发布日期,标题,笔记内容,就是找不到笔记的视频地址


#https://sns-video-bd.xhscdn.com/stream/110/4/01e6f2862ea512080103770392235ce665_4.mp4
#https://sns-video-bd.xhscdn.com/stream/110/433/01e6deeaf77fd9750103700391d8a6b9a7_433.mp4