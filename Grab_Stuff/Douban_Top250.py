import requests
from lxml import etree
import pandas as pd

#爬虫思路学习 豆瓣每个电影内部评论数只能采集600条,采集250个电影,共计15万条评论,15万条标签
'''1/分析主页 先看源代码 然后观察请求,是document请求,获取到页面直接解析剧可以--就是看network网络,
看preview能直接看页面,看response能直接看到源代码信息.就是直接能看到html文档(而不是其他json格式之类)
3分析详情页,可以发现详情页得到的请求是json数据,其中也是以html形式返回--
就是看response中content-type,text/html;charset=utf-8 其中request是get
'''

def get_one_page(i):
    #t通过分析网页获得的cookies和请求头
    cookies={'BIDUPSID':'729220F41D3221D860B591658E810B58',
            'BAIDUID_BFESS':'1894EEBE3E12380A75B4BF1BCCBF2398:FG=1',
            'frodotk_db':'"c9ce5e8b01f4369c5d6b1ba105dca3d4"',
            '__utmc':'30149280',
            'BAIDUID':'1894EEBE3E12380A75B4BF1BCCBF2398:FG=1',
            '_pk_ses.100001.4cf6':'1',
            '__utmz':'30149280.1706007893.5.3.utmcsr=accounts.douban.com|utmccn=(referral)|utmcmd=referral|utmcct=/',
            '_pk_ref.100001.4cf6':'%5B%22%22%2C%22%22%2C1706225580%2C%22https%3A%2F%2Faccounts.douban.com%2F%22%5D',
            '__utma':'30149280.1679363838.1705924785.1706162621.1706225580.7',
            '__utmc':'223695111',
            'ap_v':'0,6.0',
            '__utma':'223695111.960811211.1706163992.1706163992.1706225580.2',
            'ck':'175A',
            '__utmv':'30149280.14339',
            'push_doumail_num':'0',
            '__utmb':'30149280.2.10.1706225580',
            'push_noty_num':'0',
            'c':'223695111.1980420639.1705924785.1706007893.1706162621.6',
            'dbcl2':'"143390103:nvt/p46Y8Eo"',
            '__yadk_uid':'oPMQ3xjEst8ivQBgyc9nr7QRlCQGFmXx',
            '_vwo_uuid_v2':'D03BB696D4F34549E24932F76B0D75179|1a4d18ec84a667626a1ece3a878f26ab',
            'll':'"118317"',
            '__utmb':'223695111.0.10.1706225580',
            '_pk_id.100001.4cf6':'15cf42a7c456771c.1705924784.',
            'bid':'AdKfJffLlEg',
                }
            
    headers={'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'Accept-Encoding':'gzip, deflate, br',
            'Accept-Language':'zh-CN,zh;q=0.9',
            'Connection':'keep-alive',
            'Cookie':'bid=AdKfJffLlEg; _pk_id.100001.4cf6=15cf42a7c456771c.1705924784.; ll="118317"; __yadk_uid=oPMQ3xjEst8ivQBgyc9nr7QRlCQGFmXx; _vwo_uuid_v2=D03BB696D4F34549E24932F76B0D75179|1a4d18ec84a667626a1ece3a878f26ab; push_noty_num=0; push_doumail_num=0; __utmz=30149280.1706007893.5.3.utmcsr=accounts.douban.com|utmccn=(referral)|utmcmd=referral|utmcct=/; dbcl2="143390103:nvt/p46Y8Eo"; c=223695111.1980420639.1705924785.1706007893.1706162621.6; __utmz=223695111.1706163992.1.1.utmcsr=(direct)|utmccn=(direct)|utmcmd=(none); __utmv=30149280.14339; ck=175A; _pk_ref.100001.4cf6=%5B%22%22%2C%22%22%2C1706225580%2C%22https%3A%2F%2Faccounts.douban.com%2F%22%5D; _pk_ses.100001.4cf6=1; ap_v=0,6.0; __utma=30149280.1679363838.1705924785.1706162621.1706225580.7; __utmc=30149280; __utma=223695111.960811211.1706163992.1706163992.1706225580.2; __utmb=223695111.0.10.1706225580; __utmc=223695111; __utmb=30149280.2.10.1706225580; frodotk_db="c9ce5e8b01f4369c5d6b1ba105dca3d4"',
            'Host':'movie.douban.com',
            'Referer':'https://movie.douban.com/top250',
            'Sec-Ch-Ua':'"Not_A Brand";v="8", "Chromium";v="120", "Google Chrome";v="120"',
            'Sec-Ch-Ua-Mobile':'?0',
            'Sec-Ch-Ua-Platform':'"macOS"',
            'Sec-Fetch-Dest':'document',
            'Sec-Fetch-Mode':'navigate',
            'Sec-Fetch-Site':'same-origin',
            'Sec-Fetch-User':'?1',
            'Upgrade-Insecure-Requests':'1',
            'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                }
    #设置网页参数 翻页只需要加上两个参数即可
    params={
        'start':f'{25*i}',
        'filter':'',
            }
    response=requests.get('https://movie.douban.com/top250',params=params,cookies=cookies,headers=headers)
    '''etree.HTML()解析字符串格式的html文档对象,返回_Element对象,就可以对文档进行获取了'''
    print('response.text type',type(response.text))
    #通过get请求获得的response返回的本身就是txt/html(源代码中可查),因此用response.text,
    #然后etree.HTML的参数需要html格式的文档,否则会报错
    html=etree.HTML(response.text)
    #这个获取字段的写法还是比较简洁的
    titles=html.xpath('//ol/li/div/div[2]/div[1]/a/span[1]/text()')
    titles_en=html.xpath('//ol/li/div/div[2]/div[1]/a/span[2]/text()')
    hrefs=html.xpath('//ol/li/div/div[2]/div[1]/a/@href')#这是下一页的链接地址
    ratings=html.xpath('//ol/li/div/div[2]/div[2]/div/span[2]/text()')

    df=pd.DataFrame([titles,titles_en,hrefs,ratings],index=['tittle','tittle_en','href','rating']).T
    return df

if __name__=='__main__':
    df_list=[]
    for i in range(11):
        df=get_one_page(i)
        df_list.append(df)
    df=pd.concat(df_list)
    df['id']=df['href'].map(lambda x: x.split('/')[-2])#只是获取链接后面的ID
    #整句的意思是把href中的URL地址提取出ID那部分,然后再赋值加入到原来的data frame文件中
    #df.to_csv('Scrab_Stuff/Douban_Top250.csv',index=False)