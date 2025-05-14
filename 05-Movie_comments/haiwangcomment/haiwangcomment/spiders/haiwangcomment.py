#这里是爬虫函数
import scrapy
import urllib.request
from bs4 import BeautifulSoup
from haiwangcomment.items import HaiwangcommentItem

class haiwangcomment(scrapy.Spider):
    name='haiwangcomment'
    def start_requests(self):
        #翻页地址获取,存放在列表urls中
        urls=["https://movie.douban.com/subject/30444942/comments?sort=new_score&status=P"]
        for i in range(50):
            k=(i+1)*20
            url_="https://movie.douban.com/subject/30444942/comments?start="+str(k)+"&limit=20&status=P&sort=new_score"
            urls.append(url_)
        for url in urls:
            request=scrapy.Request(url=url,callback=self.parse)
            yield request


    #获取网页内容,返回 html文档
    def get_html(url_3):
        headers={'user-agent':'Mozilla/5.0'}
        resp1=urllib.request.Request(url_3,headers=headers)
        resp=urllib.request.urlopen(resp1)
        data=resp.read()
        html=data.decode()
        return html


    def parse(self,response): 
        data=response.body.decode()  
        #通过html文档获取该页评论,地址
        soup=BeautifulSoup(data,"lxml")
        comments_data=soup.find_all('div',class_='comment-item')
        i=0
        for comment_data in comments_data:
            i=i+1
            co_id=comment_data.find('span',class_='comment-info').find('a').text
            co_location=comment_data.find('span',class_='comment-location').text
            co_text=comment_data.find('span',class_='short').text.replace("\n", "")
            co_time=comment_data.find('span',class_='comment-time').string.strip()
            #co_rate=comment_data.find('span',class_='comment-info')
            #print("第",i,"条评论",co_location,co_id,co_time,co_text)
            item=HaiwangcommentItem()
            item["co_id"]=co_id
            item["co_location"]=co_location
            item["co_time"]=co_time
            item["co_text"]=co_text
            yield item

'''cd xiaoyupractice/Myown_Stuff/haiwangcomment
scrapy crawl haiwangcomment'''