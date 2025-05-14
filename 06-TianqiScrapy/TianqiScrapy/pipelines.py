# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import os

class TianqiscrapyPipeline:
    def open_spider(self,spider):
        #爬虫开始的时候执行一次
        print("open_spider")
        self.fobj=open("Scrab_Stuff/TianqiScrapy/weather.txt","wt",encoding="utf-8")

    def close_spider(self,spider):
        #爬虫开始的时候执行一次
        print("close_spider")
        self.fobj.close()

    def process_item(self, item, spider):
        #每次yield item的时候就执行一次
        city=item["city"]
        date=item["date"]
        wea=item["wea"]
        hightem=item["hightem"]
        lowtem=item["lowtem"]
        self.fobj.write(("%s,%s,%s,%s,%s\n"%(city,date,wea,hightem,lowtem)))
        print("pipelines",city,date,wea,hightem,'/',lowtem)
        return item
