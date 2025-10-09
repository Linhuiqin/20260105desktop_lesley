# -*- coding: utf-8 -*-
"""
Basic idea of the program:
     1. Grab a few webpages from sina and extract the roll news subjects
     2. Segment words using Python the package jieba
         2.1 Filter out the stop words
         2.2 Only keep nouns
     3. Load all the words(with some appearing multiple times) into the package wordcloud
     4. That's it!

@author: Dazhuang
	 
"""

import jieba.posseg as pseg#词性标注
#https://blog.csdn.net/wang263334857/article/details/98310063?ops_request_misc=%257B%2522request%255Fid%2522%253A%2522170487792516800215079404%2522%252C%2522scm%2522%253A%252220140713.130102334..%2522%257D&request_id=170487792516800215079404&biz_id=0&utm_medium=distribute.pc_search_result.none-task-blog-2~all~sobaiduend~default-2-98310063-null-null.142^v99^pc_search_result_base6&utm_term=import%20jieba.posseg&spm=1018.2226.3001.4187
import matplotlib.pyplot as plt
from os import path
import re
import requests
# import time
from imageio import imread
from wordcloud import WordCloud
plt.style.use("ggplot")

#抓取新浪某个网页中的新闻标题,存入在subject.txt文件中
def fetch_sina_news():
    # PATTERN = re.compile('.shtml" target="_blank">(.*?)</a><span>(.*?)</span></li>')
    PATTERN = re.compile('"title":(.*?),')#re模块用于提取base_url中的标题
    # BASE_URL = "http://roll.news.sina.com.cn/news/gnxw/gdxw1/index_"
    #这是直接找了一个html静态网址,新浪现在要登陆才能爬取 很麻烦
    BASE_URL = 'https://feed.mix.sina.com.cn/api/roll/get?pageid=153&lid=2509&k=&num=50&page=1&r=0.07257693576113322&callback=jQuery11120328721464028469_1556541915945&_=1556541915947'
    # MAX_PAGE_NUM = 10
    with open('subjects_demo.txt', 'w', encoding='utf-8') as f:#利用re模块把提取出的标题存入subjects.txt文件中
        #for i in range(1, MAX_PAGE_NUM):
        #print('Downloading page #{}'.format(i))
        # r = requests.get(BASE_URL + str(i)+'.shtml')
        r = requests.get(BASE_URL)
        # r.encoding='gb2312'
        # data = r.text
        data = r.text.encode('utf-8').decode('unicode-escape')

        p = re.findall(PATTERN, data)#爬取标题

        for s in p:
            # f.write(s[0])
            f.write(s)#把爬取的标题写入subject.txt这个文件中
        # time.sleep(5)


def extract_words():
    with open('subjects.txt', 'r', encoding='utf-8') as f:
        news_subjects = f.readlines()

    stop_words = set(line.strip()
                     for line in open('WanZhuanShuJu/8.2XinLang/stopwords.txt', encoding='utf-8'))

    newslist = []

    for subject in news_subjects:
        if subject.isspace():
            continue

        # segment words line by line
        p = re.compile(
            "n[a-z0-9]{0,2}")  # n, nr, ns, ... are the flags of nouns
        word_list = pseg.cut(subject)
        for word, flag in word_list:
            if not word in stop_words and p.search(flag) != None:
                newslist.append(word)

    # Using Counter function to compute word frequency
    # from collections import Counter
    # content = Counter(newslist)
    # Manually compute word frequency
    content = {}
    for item in newslist:
        content[item] = content.get(item, 0) + 1
    #
    d = path.dirname(__file__)
    mask_image = imread(path.join(d, "mickey.png"))
    Wc = WordCloud(
        font_path='simhei.ttf',
        background_color='white',  # color of background
        mask=mask_image,
        colormap='Oranges',  # the color map of words
        max_words=50)
    wordcloud = Wc.generate_from_frequencies(content)
    # Display the generated image:
    plt.imshow(wordcloud)
    plt.axis("off")
    wordcloud.to_file('wordcloud.jpg')
    # Or save the map with plt.savefig to control the image dpi
    # plt.savefig('wordcloud.jpg', dpi=200)
    plt.show()


if __name__ == "__main__":
    fetch_sina_news()
    extract_words()
