#这个就是我们的爬虫程序
import scrapy#scrapy这个程序包中包含request和response类
from scrapy.selector import Selector
from bs4 import BeautifulSoup
from TianqiScrapy.items import TianqiscrapyItem

class tianqiSpider(scrapy.Spider):#任何一个爬虫程序类都必须继承于scrapy.Spider类
        name="tianqiSpider"#这是本次编写的爬虫名称

        def start_requests(self):#这个是程序的入口函数
            urls={"深圳":"http://www.weather.com.cn/weather/101280601.shtml",
                  "北京":"http://www.weather.com.cn/weather/101010100.shtml"}
            #这个是爬虫程序的入口地址
            for city in urls.keys():
                 url=urls[city]
                 request=scrapy.Request(url=url,callback=self.parse)
                 request.meta["city"]=city#赋值给request默认meta属性里面,主要用于传递参数
                 yield request
            #建立scrapy.Request
            #请求类，向这个类提供网页地址，爬取完成后执行默认的回调函数parse
        #上面这个入口函数可以用下面这行代码代替,效果是一样的
        #start_urls=['http://www.weather.com.cn/weather/101230701.shtml']。入口地址可有多个，因此它是一个列表
            
        def parse(self,response):#这个是响应的回调函数,获取的response就是网页数据
            city=response.meta["city"]
            data=response.body.decode()
            '''response.body是网站相应的二进制数据，即网页内容通过decode解码后变成字符串'''
            s=Selector(text=data)
            lis=s.xpath(".//ul[@class='t clearfix']//li")
            for li in lis:
                date=li.xpath('./h1/text()').extract_first()
                wea=li.xpath(".//p[@class='wea']/text()").extract_first()
                hightem=li.xpath('.//p[@class="tem"]/span/text()').extract_first()
                lowtem=li.xpath('.//p[@class="tem"]/i/text()').extract_first()
                
                item=TianqiscrapyItem()
                item["city"]=city
                item["date"]=date
                item["wea"]=wea
                item["hightem"]=hightem
                item["lowtem"]=lowtem
                yield item

            #用beautifulsoup
            # soup=BeautifulSoup(data,"lxml")
            # lis=soup.select("ul[class='t clearfix'] li")
            # for li in lis:
            #     date=li.select('h1')[0].text
            #     wea=li.select("p[class='wea']")[0].text
            #     hightem=li.select('span')[0].text
            #     lowtem=li.select('i')[0].text
            #     print(date,wea,hightem,'/',lowtem)