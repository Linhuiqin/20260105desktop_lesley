

import requests,json,re
from bs4 import BeautifulSoup
import os

def get_onepage(url):
    i=1
    r=requests.get(url)#获取网页内容
    location_1=r.text.find('{')# json有他特定的格式,要清除首位多余的字符
    text=r.text[location_1:-1]#清除首尾字符
    json_datas=json.loads(text)#这步如果行得通说明是符合json格式的,但是程序显示的格式只会是list或者dict
    #因为json是由list和dict嵌套组合而成的
    print(type(json_datas))#这里json是字典形式,所以获取内容用字典的方法就可以
    path_1="WanZhuanShuJu/8.2XinLang/subjects_demo.txt"
    #if os.path.exists(path_1):
    #   os.remove(path_1)
    for data in json_datas['result']['data']['list']:#通过键取到对应的值,在list这个键对应的值下面是列表形式
        print(i,data['title'])
        i=i+1
        with open(path_1,"a") as f:#以只追加写入的方式打开文件
            f.write(data['title']+'\t')#写入文件
            f.close()      

def get_pages(url_1,url_2,p,k):#循环遍历多个网页,获取每个网页中的标题数据
    for i in range(50):
          print(k,'page',p)
          url=url_1+str(p)+url_2+str(k)
          k=k+1
          p=p+1
          get_onepage(url)


url_1="https://uifs.sina.cn/api/flow?_ukey=i-interface-wap_api-layout_col&showcid=56261&col=56261&level=1%2C2&show_num=20&page="
url_2="&act=more&jsoncallback=callbackFunction&callback=Zepto"
k=1704899392515
get_pages(url_1,url_2,1,k)

#json上花了很多时间!!!
#还有一个问题还未解决,就是每次新运行的时候,txt文件无法自动清空,因为弄的是只添加模式,这个得优化一下
#写这个唯一目的就是抓取数据套用到那个下载下来的程序上运行看下