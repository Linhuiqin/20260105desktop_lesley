from scrapy import cmdline#固定写法

cmdline.execute("scrapy crawl tianqiSpider -s LOG_ENABLED=False".split())
'''执行myspider中的爬虫程序内容
这一句是固定写法
在命令行中执行scrapy crawl mySpider -s LOG_ENABLED=False这句一样效果
(这里myspider要写自己的爬虫名字)
 -s LOG_ENABLED=False表示不显示调试信息'''
# from scrapy.cmdline import execute
# #excute 执行scrapy命令
# import os  # 用来设置路径
# import sys   # 调用系统环境，就如同cmd中执行命令一样
# sys.path.append(os.path.dirname(os.path.abspath(__file__)))
# execute(["scrapy", "crawl", "tianqiSpider"])  # 这样一行代码就可以了

#cd xiaoyupractice/Myown_Stuff/TianqiScrapy/
#scrapy crawl tianqiSpider