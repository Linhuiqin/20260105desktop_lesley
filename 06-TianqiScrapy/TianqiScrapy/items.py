# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class TianqiscrapyItem(scrapy.Item):
    city = scrapy.Field()
    date = scrapy.Field()
    wea = scrapy.Field()
    hightem = scrapy.Field()
    lowtem = scrapy.Field()
    pass
