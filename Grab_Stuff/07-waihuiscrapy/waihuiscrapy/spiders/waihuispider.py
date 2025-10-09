import scrapy
from scrapy.selector import Selector
class waihuispider(scrapy.Spider):#任何一个爬虫程序类都必须继承于scrapy.Spider类
        name="waihuispider"#这是本次编写的爬虫名称
        count=0

        def start_requests(self):#这个是程序的入口函数
            self.page=0
            url="http://fx.cmbchina.com/hq/History.aspx?startdate=2022-01-01&enddate=2022-09-06&nbr=%u65B0%u897F%u5170%u5143&type=days"#这个是爬虫程序的入口地址
            yield scrapy.Request(url=url,callback=self.parse)
        
        def getData(self,selector):
            return 


        def parse(self,response):
            print(response.url,'----------------------------------')#打印网站地址
            data=response.body.decode()
            selector=Selector(text=data)
            s=selector.xpath("//tr/th")
            trs=selector.xpath("//div[@class='contentshow']//div[@class='box']//table//tr")
            print('--------------------------------------------------',s,trs,'-------------------------------------------------')
         