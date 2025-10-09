'''获取某条微博评论中前10页的评论表情包图片,并下载下来

通过观察会发现,每向后翻一页,评论地址都是有关联的,故此可以迭代爬取多页


第一页评论地址https://m.weibo.cn/comments/hotflow?id=4333036507864049&mid=4333036507864049&max_id_type=0
       第二页https://m.weibo.cn/comments/hotflow?id=4333036507864049&mid=4333036507864049&max_id=174979505889554&max_id_type=0
            https://m.weibo.cn/comments/hotflow?id=4333036507864049&mid=4333036507864049&max_id=174979505889554&max_id_type=0'''

#爬取的电脑网页链接https://weibo.com/2610874582/HdRqGwZNv
#对应的手机网页链接https://m.weibo.cn/2610874582/4333036507864049（手机网页和客户端地址一样）
#博主说微博在手机网页端比较容易获取（这个应该是经验之谈，我记住就好）

import requests
import urllib.request
import json
import os
import pandas as pd

#获取下一页网页ID地址信息
def get_next_url(html):   
    data_biaoqing=json.loads(html.text)
    next_url_id=data_biaoqing.get('max_id')
    print('next_url_id-------',next_url_id)
    url_next='https://weibo.com/ajax/statuses/buildComments?flow=0&is_reload=1&id=4333036507864049&is_show_bulletin=2&is_mix=0&max_id='+str(next_url_id)+'&count=20&uid=2610874582&fetch_level=0&locale=zh-CN'
    print('url_next-------',url_next)
    return url_next#返回的是URL地址



#通过传入的网络地址 获取html(为response对象)
def url_text(url):
    wangye_cookies = {
            'XSRF-TOKEN':'_4peY-PEsbd_S30As-zkFwFD',
            'WBPSESS':'vLWAaMqi5WyKkkI1MDkl6jH14lGvCwfAXp4m92OPEJttgWJc-KDlaoD9WDuVXl-hhM5zYAh0VIIlzgeguAbL118NDsScbLQ6l7EuoGjK8NIF59Zl9ojFGD-qrAiadN7a_LHY6mt6Mx7jl-lm7gzFlw==',
            '_s_tentry':'-',
            'ALF':'1708421731',
            'Apache':'2597156678977.355.1706109619069',
            'SUB':'_2A25IqJUyDeRhGeVN7FET8y7OzD6IHXVrx6j6rDV8PUJbkNAGLVXDkW1NTJAxeEifriJIDDOUx_kOYAJBsHhTvWHK',
            'ULV':'1706109619076:2:2:1:2597156678977.355.1706109619069:1705757054212',
            'SUBP':'0033WrSXqPxfM725Ws9jqgMF55529P9D9WWMoAwVSAy9rZJpsd6oNYY15JpX5KzhUgL.Foe0S0eEe05ES0z2dJLoIpYLxKqL1--L1KMLxKqL1heLBK5LxKML1K5LBoB71K5R',
            'SINAGLOBAL':'922023250317.9226.1705757054202',
            }
    shouji_cookies={'XSRF-TOKEN':'268e5c',
            'M_WEIBOCN_PARAMS':'oid%3D4333036507864049%26luicode%3D20000061%26lfid%3D4333036507864049%26uicode%3D20000061%26fid%3D4333036507864049',
            'WEIBOCN_FROM':'1110106030',
            'SUB':'_2A25IqJUyDeRhGeVN7FET8y7OzD6IHXVrx6j6rDV6PUJbktAGLULWkW1NTJAxeEIll_YtZXCKIHm1Ef1atkABPqSJ',
            'ALF':'1708421732',
            'BIDUPSID':'729220F41D3221D860B591658E810B58',
            '_T_WM':'98517357212',
            'SUBP':'0033WrSXqPxfM725Ws9jqgMF55529P9D9WWMoAwVSAy9rZJpsd6oNYY15JpX5KzhUgL.Foe0S0eEe05ES0z2dJLoIpYLxKqL1--L1KMLxKqL1heLBK5LxKML1K5LBoB71K5R',	
            'BAIDUID_BFESS':'1894EEBE3E12380A75B4BF1BCCBF2398:FG=1',
            'BAIDUID':'1894EEBE3E12380A75B4BF1BCCBF2398:FG=1',}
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
            }
    html=requests.get(url,cookies=shouji_cookies,headers=headers)
    return html


#获取一页表情包图片地址
def get_one_page_picture(url,i):
    html=url_text(url)
    data_biaoqing=json.loads(html.text)
    #获取下一页的网页max_id
    max_id=data_biaoqing.get('data').get('max_id')
    next_url=url_next='https://m.weibo.cn/comments/hotflow?id=4333036507864049&mid=4333036507864049&max_id='+str(max_id)+'&max_id_type=0'
    print('#获取下一页的网页max_id',max_id)
    root='Scrab_Stuff/WeiBo_demo_picture/'#定义一个根目录
    try:
        for k in range(18):
            pic_id=data_biaoqing.get('data').get('data')[k].get('pic').get('large').get('url')
            path=root+'第'+str(i+1)+'页第'+str(k)+'张'+pic_id.split('/')[-1]#url.split('/')[-1]指URL反斜杠分隔的最后一段
            try:
                if not os.path.exists(root):#判断当前根目录存不存在，不存在就建立一个
                    os.mkdir(root)
                if not os.path.exists(path):#判断这个文件是否粗存在
                    r=requests.get(pic_id)
                    with open(path,'wb') as f:
                            f.write(r.content)
                            f.close()
                            print("文件保存成功")
                else:
                    print("文件已存在")
            except:
                print("文件爬取失败")
    except Exception as err:
            print(err)
    return url_next

url='https://m.weibo.cn/comments/hotflow?id=4333036507864049&mid=4333036507864049&max_id_type=0'
for i in range(50):
    next_url=get_one_page_picture(url,i)
    url=next_url
#经验教训-用手机网页爬取比电脑网页爬取简单太多了
#虽然设置了cookie,但是爬取到14页就又被限制了





    