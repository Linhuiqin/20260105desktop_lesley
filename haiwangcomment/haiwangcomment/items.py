# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class HaiwangcommentItem(scrapy.Item):
    co_id = scrapy.Field()
    co_location = scrapy.Field()
    co_text = scrapy.Field()
    co_time = scrapy.Field()
    pass
