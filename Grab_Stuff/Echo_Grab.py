import requests
from bs4 import BeautifulSoup
import csv



#翻页地址获取,存放在一个列表中
def get_urls():
    urls=["https://movie.douban.com/subject/35412375/comments?limit=20&status=P&sort=new_score"]
    for i in range(50):
        k=(i+1)*20
        urls.append("https://movie.douban.com/subject/35412375/comments?start="+str(k)+"&limit=20&status=P&sort=new_score")
    return urls

#获取网页内容,返回 html文档
def get_html(url_3):
    cookies={
            'dbcl2':'"143390103:nvt/p46Y8Eo"',
            'ck':'175A',
            '__utma':'30149280.1679363838.1705924785.1706007893.1706162621.6',
            '_pk_ref.100001.4cf6':'%5B%22%22%2C%22%22%2C1706162621%2C%22https%3A%2F%2Faccounts.douban.com%2F%22%5D',
            '__utmz':'223695111.1706007893.5.3.utmcsr=accounts.douban.com|utmccn=(referral)|utmcmd=referral|utmcct=/',
            '__utmb':'30149280.0.10.1706162621',
            '__utmz':'30149280.1706007893.5.3.utmcsr=accounts.douban.com|utmccn=(referral)|utmcmd=referral|utmcct=/',
            'push_doumail_num':'0',
            'c':'223695111.1980420639.1705924785.1706007893.1706162621.6',
            '_pk_ses.100001.4cf6':'1',
            'push_noty_num':'0',
            '_vwo_uuid_v2':'D03BB696D4F34549E24932F76B0D75179|1a4d18ec84a667626a1ece3a878f26ab',
            'll':'"118317"',
            '__utmb':'223695111.0.10.1706162621',
            '_pk_id.100001.4cf6':'15cf42a7c456771c.1705924784.',
            'ap_v':'0,6.0',
            '__utmc':'223695111',
            '__yadk_uid':'oPMQ3xjEst8ivQBgyc9nr7QRlCQGFmXx',
            '__utmc':'30149280',
            'bid':'AdKfJffLlEg',
            }
    #headers={'user-agent':'Mozilla/5.0'}
    headers = {
            'authority': 's.weibo.com',
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
            'referer': 'https://s.weibo.com/weibo?q=%23%E6%96%B0%E9%97%BB%E5%AD%A6%E6%95%99%E6%8E%88%E6%80%92%E6%80%BC%E5%BC%A0%E9%9B%AA%E5%B3%B0%23&nodup=1',
            'sec-ch-ua': '"Chromium";v="116", "Not)A;Brand";v="24", "Microsoft Edge";v="116"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'document',
            'sec-fetch-mode': 'navigate',
            'sec-fetch-site': 'same-origin',
            'sec-fetch-user': '?1',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36 Edg/116.0.1938.69',
            }
    response=requests.get(url_3,cookies=cookies,headers=headers)
    if response.status_code==200:
            html=response.text  
    return html

#通过html文档获取该页评论,地址
def get_text(html,i):
    soup=BeautifulSoup(html,"lxml")
    comments_data=soup.find_all('div',class_='comment-item')
    f=open('Myown_Stuff/Echo_comment.csv','a+',encoding='utf-8',newline="")
    csv_echo=csv.writer(f)
    #标题只写一次 不参与循环
    if i<2:
        csv_echo.writerow(['','用户名','评论时间','用户ip','评论内容'])
    else:
        pass
    for comment_data in comments_data:
        i=i+1
        co_id=comment_data.find('span',class_='comment-info').find('a').text
        co_text=comment_data.find('span',class_='short').text.replace("\n", "")
        co_location=comment_data.find('span',class_='comment-location').text
        co_time=comment_data.find('span',class_='comment-time').string.strip()
        #co_rate=comment_data.find('span',class_='allstar40 rating').text
        #print("第",i,"条评论",co_location,co_text)
        csv_echo.writerow([i,co_id,co_time,co_location,co_text])
    f.close()

count=0
for url in get_urls():
    print(url)
    get_text(get_html(url),count)
    count=count+20 
'''如果没有登录去访问,则爬取10页以上就会403报错,即没有访问权限
    设置cookie之后,就没问题
    进过测试,可以爬取到第30页,也就是前600条评价,但网址写的是一共有1061人看过
    ,翻到第31页就会显示页面不存在'''

