'''获取某条微博评论中某一页的评论表情包图片,并下载下来'''

#爬取的电脑网页链接https://weibo.com/2610874582/HdRqGwZNv
#对应的手机网页链接https://m.weibo.cn/2610874582/4333036507864049（手机网页和客户端地址一样）
#博主说微博在手机网页端比较容易获取（这个应该是经验之谈，我记住就好）

import requests
import json
import os
# url='https://m.weibo.cn/comments/hotflow?id=4333036507864049&mid=4333036507864049&max_id_type=0'
url='https://m.weibo.cn/comments/hotflow?id=4333036507864049&mid=4333036507864049&max_id=174979505889554&max_id_type=0'
r=requests.get(url)
print(r.status_code,r.text)

#获取下一页网页ID地址信息
data_biaoqing=json.loads(r.text)
next_url_id=data_biaoqing.get('data').get('max_id')

#获取表情包图片地址
root='Scrab_Stuff/WeiBo_demo_picture/'#定义一个根目录
for i in range(18):
    url_face=data_biaoqing.get('data').get('data')[i].get('pic').get('large').get('url')
   # print(url_face)
    path=root+url_face.split('/')[-1]#url.split('/')[-1]指URL反斜杠分隔的最后一段
    try:
        if not os.path.exists(root):#判断当前根目录存不存在，不存在就建立一个
            os.mkdir(root)
        if not os.path.exists(path):#判断这个文件是否粗存在
           r=requests.get(url_face)
           with open(path,'wb') as f:
                f.write(r.content)
                f.close()
                print("文件保存成功")
        else:
            print("文件已存在")
    except:
         print("文件爬取失败")
            
#小结-芜湖，成功啦，成功爬取首页评论的18条评论中的图片（表情包），存储在根文件夹
#Myown_Stuff/WeiBo_demo_picture文件夹下。下面的代码尝试抓取前十页评论的所有图片