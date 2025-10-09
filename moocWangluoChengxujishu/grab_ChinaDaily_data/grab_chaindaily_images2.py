#爬取该网站1-10页所有图像 用多线程 同时用time函数记录了爬取时间

import urllib.request
from bs4 import BeautifulSoup
import os
import threading
import time

def getimages(url,i):
    global count,threads
    try:
        resp=urllib.request.urlopen(url)
        data=resp.read()
        data=data.decode()#获取网页内容
    except Exception as err:
        print(err)
    urls=[]
    soup=BeautifulSoup(data,"lxml")
    images=soup.select("img")
    for image in images:
        src=image["src"]
        print(src)
        url=urllib.request.urljoin(url,src)#获取图片地址
        # p=src.rfind(".")
        # ext=""
        # if p>=0:
        #     ext=src[p:]这个用来找后缀名的方法不错
        if url not in urls:
            urls.append(url)
            #download(url,i)#下载图片
            count=count+1
            T=threading.Thread(target=download,args=(url,count,i))
            T.start()
            threads.append(T)


def download(url,count,i):
    #global count
    #count=count+1
    root="moocWangluoChengxujishu/grab_ChinaDaily_images/"+str(i)+"/"
    try:
        if url[len(url)-4]==".":
            ext=url[len(url)-4:]
        elif url[len(url)-5]==".":
            ext=url[len(url)-5:]
        else:
            ext=""
        path=root+"ChinaDaily-Images:"+str(i)+str(count)+ext
        if not os.path.exists("moocWangluoChengxujishu/grab_ChinaDaily_images/"):
            os.mkdir("moocWangluoChengxujishu/grab_ChinaDaily_images/")
        if not os.path.exists(root):
            os.mkdir(root)
        if not os.path.exists(path):
            req=urllib.request.urlopen(url)
            data=req.read()
            fobj=open(path,"wb")
            fobj.write(data)
            fobj.close()
            print("download",path)
        else:
            print("文件已存在")
    except Exception as err:
        print(err)



url_cd="http://www.chinadaily.com.cn/travel/citytours"
count=0
threads=[]
A=time.time ()
for i in range(5):
    next_url_cd=url_cd+"/page_"+str(i+1)+".html"
    print(next_url_cd)
    getimages(next_url_cd,i)
    count=0
for t in threads:
    t.join()
print("The End")
B=time.time()
print ("多线程使用时间",B-A)
#成功🏅️哦呼!把这个网站单页的所有图像都下载下来了