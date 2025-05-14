# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import os
import sqlite3



class HaiwangcommentPipeline:

    def open_spider(self,spider):
        #p爬虫开始的时候执行一次
        print('open_spider')
        # self.fobj=open("haiwangcomment/Auquanman_Comment.txt","wt",encoding="utf-8")
        self.con=sqlite3.connect("Auquanman_comment.db")
        self.cursor=self.con.cursor()
        try:
            self.cursor.execute("drop table Aquanman_comment.db")#如果已有这个表格那就把它删掉
        except:
            pass
        sql="create table Aquanman_comment(co_id varchar(16),co_location varchar(16),co_time varchar(32),co_text varchar(2048))"
        self.cursor.execute(sql)

    def close_spider(self,spider):
        #爬虫结束的时候执行一次
        print("oclose_spider")
        # self.fobj.close()
        self.con.commit()
        self.con.close()

    def process_item(self, item, spider):
        co_id=item["co_id"]
        co_location=item["co_location"]
        co_time=item["co_time"]
        co_text=item["co_text"]
        #print(co_location,co_id,co_time,co_text)
        #self.fobj.write(("%s,%s,%s,%s\n"%(co_id,co_location,co_time,co_text)))
        sql="insert into Aquanman_comment (co_id,co_location,co_time,co_text)values (?,?,?,?)"
        try:
            self.cursor.execute(sql,[co_id,co_location,co_time,co_text])
        except Exception as err:
            print(err)
        return item
