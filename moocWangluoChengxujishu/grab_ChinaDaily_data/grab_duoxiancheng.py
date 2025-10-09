#多线程优点
#可以把占据长时间的程序中的任务放到后台去处理
#在一些等待的任务实现上如用户输入,文件读写和网络收发数据等,线程可以释放一些珍贵的资源如内存占用等等
#每个线程都有他自己的一组CPU寄存器,称为线程的上下文,该上下文反映了线程上次运行该线程的CPU寄存器的状态
#在其他线程正在运行时,线程可以暂时搁置(睡眠),这就是线程的退让
#单线程爬取中国天气网的所有图像文件,并保存到程序所在文件夹的grab_TianQi_images文件夹中
#单线程爬取的缺点是如果一个数据爬取的过程很慢,那么后面的数据就要一直等前面这个爬取好了,才能到它
#所以真正的爬虫程序应该是一个多线程的程序
from bs4 import BeautifulSoup
#from bs4 import Unicodedamit
import urllib.request
import os
import threading

def imagesSpider(start_url):
    global count,threads
    try:
        urls=[]
        req=urllib.request.Request(start_url,headers=headers)
        data=urllib.request.urlopen(req)
        data=data.read()
        #dammit=Unicodedamit(data,["utf-8","gbk"])
        #data=dammit.unicode_markup
        soup=BeautifulSoup(data)
        images=soup.select("img")
        for image in images:
            try:
                src=image["src"]#找到imag图像的src(在html中 图像网址会在src=...这上面)
                url=urllib.request.urljoin(start_url,src)#联结成一个新的图像地址
                if url not in urls:#这个地址如果没有被爬取过,则用download函数去爬取对应的图像
                    urls.append(url)#获取到要下载的图片url信息后,开启一个线程
                    print(url)
                    #download(url)
                    count=count+1
                    T=threading.Thread(target=download,args=(url,count))#这里的意思是download有两个参数
                    T.start()
                    threads.append(T)#为了记住线程,专门做了一个列表
                    #以上线程部分做的就是,如果我找到一个图像地址,那么我就启动一个线程去下载这个图像           
            except Exception as err:
                print(err)
    except Exception as err:
        print(err)


def download(url,count):
    #global count#用于记录爬取了多少个图像
    root="moocWangluoChengxujishu/grab_TianQi_images/"
    #当前这个py文件目录就是这里的根目录(如果写xiaoyupractice/mooc等等这个路径就会报错)
    try:
        #count=count+1#计数
        if(url[len(url)-4]=="."):
            ext=url[len(url)-4:]#获取图像的后缀名(在这里有.png有.jpg)
        else:
            ext=""
        path=root+"images\\"+str(count)+ext#确定一会图像要存储的路径(包括了新定义的下载文件名)
        if not os.path.exists(root):#如果该文件路径不存在,则新建一个
            os.mkdir(root)
        if not os.path.exists(path):#如果该路径下的该图片文件不存在,则执行以下程序
            req=urllib.request.Request(url,headers=headers)#访问该图像地址
            data=urllib.request.urlopen(req,timeout=100)
            #如果100毫秒还下载不了这个图像,那我们就放弃这个图像
            data=data.read()#从图像URL中读取图像数据
            fobj=open(path,"wb")
            #打开一个空图像文件名,图像名称命名方式是以images\\开头,加上个数再加上从网站上获取的图像后缀名
            fobj.write(data)#然后把图像内容写入上面那个空文件名中,这就完成了所谓的下载图像文件
            fobj.close()
            print("download"+str(count)+ext)
        else:#如果该路径下的该文件存在,则打印文件已存在
            print("文件已存在")
    except Exception as err:
        print(err)

start_url="http://www.weather.com.cn/weather/101280601.shtml"
headers={"User-Agent":"Mozilla/5.0"}
count=0
threads=[]
imagesSpider(start_url)

for t in threads:#即在所有的线程threads中调用t.join
    t.join()#等待所有子线程运行结束,再结束主线程
print("The End")