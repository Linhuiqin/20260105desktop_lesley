import requests
from bs4 import BeautifulSoup
import pandas as pd
from tqdm import tqdm

# '''看网络network中的headers中的response headers的content-Type,
# 写的是application/json;charset=utf-8意思就是返回的是json格式的
# 也就是get请求获取到的response.text会是json格式(打印出来写的都会是string字符串格式)'''

# def get_one_page_detail(id,i):
#     #t通过分析网页获得的cookies和请求头
#     cookies={'BIDUPSID':'729220F41D3221D860B591658E810B58',
#             'BAIDUID_BFESS':'1894EEBE3E12380A75B4BF1BCCBF2398:FG=1',
#             'frodotk_db':'"c9ce5e8b01f4369c5d6b1ba105dca3d4"',
#             '__utmc':'30149280',
#             'BAIDUID':'1894EEBE3E12380A75B4BF1BCCBF2398:FG=1',
#             '_pk_ses.100001.4cf6':'1',
#             '__utmz':'30149280.1706007893.5.3.utmcsr=accounts.douban.com|utmccn=(referral)|utmcmd=referral|utmcct=/',
#             '_pk_ref.100001.4cf6':'%5B%22%22%2C%22%22%2C1706225580%2C%22https%3A%2F%2Faccounts.douban.com%2F%22%5D',
#             '__utma':'30149280.1679363838.1705924785.1706162621.1706225580.7',
#             '__utmc':'223695111',
#             'ap_v':'0,6.0',
#             '__utma':'223695111.960811211.1706163992.1706163992.1706225580.2',
#             'ck':'175A',
#             '__utmv':'30149280.14339',
#             'push_doumail_num':'0',
#             '__utmb':'30149280.2.10.1706225580',
#             'push_noty_num':'0',
#             'c':'223695111.1980420639.1705924785.1706007893.1706162621.6',
#             'dbcl2':'"143390103:nvt/p46Y8Eo"',
#             '__yadk_uid':'oPMQ3xjEst8ivQBgyc9nr7QRlCQGFmXx',
#             '_vwo_uuid_v2':'D03BB696D4F34549E24932F76B0D75179|1a4d18ec84a667626a1ece3a878f26ab',
#             'll':'"118317"',
#             '__utmb':'223695111.0.10.1706225580',
#             '_pk_id.100001.4cf6':'15cf42a7c456771c.1705924784.',
#             'bid':'AdKfJffLlEg',
#                 }
            
#     headers={'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
#             'Accept-Encoding':'gzip, deflate, br',
#             'Accept-Language':'zh-CN,zh;q=0.9',
#             'Connection':'keep-alive',
#             'Cookie':'bid=AdKfJffLlEg; _pk_id.100001.4cf6=15cf42a7c456771c.1705924784.; ll="118317"; __yadk_uid=oPMQ3xjEst8ivQBgyc9nr7QRlCQGFmXx; _vwo_uuid_v2=D03BB696D4F34549E24932F76B0D75179|1a4d18ec84a667626a1ece3a878f26ab; push_noty_num=0; push_doumail_num=0; __utmz=30149280.1706007893.5.3.utmcsr=accounts.douban.com|utmccn=(referral)|utmcmd=referral|utmcct=/; dbcl2="143390103:nvt/p46Y8Eo"; c=223695111.1980420639.1705924785.1706007893.1706162621.6; __utmz=223695111.1706163992.1.1.utmcsr=(direct)|utmccn=(direct)|utmcmd=(none); __utmv=30149280.14339; ck=175A; _pk_ref.100001.4cf6=%5B%22%22%2C%22%22%2C1706225580%2C%22https%3A%2F%2Faccounts.douban.com%2F%22%5D; _pk_ses.100001.4cf6=1; ap_v=0,6.0; __utma=30149280.1679363838.1705924785.1706162621.1706225580.7; __utmc=30149280; __utma=223695111.960811211.1706163992.1706163992.1706225580.2; __utmb=223695111.0.10.1706225580; __utmc=223695111; __utmb=30149280.2.10.1706225580; frodotk_db="c9ce5e8b01f4369c5d6b1ba105dca3d4"',
#             'Host':'movie.douban.com',
#             'Referer':'https://movie.douban.com/top250',
#             'Sec-Ch-Ua':'"Not_A Brand";v="8", "Chromium";v="120", "Google Chrome";v="120"',
#             'Sec-Ch-Ua-Mobile':'?0',
#             'Sec-Ch-Ua-Platform':'"macOS"',
#             'Sec-Fetch-Dest':'document',
#             'Sec-Fetch-Mode':'navigate',
#             'Sec-Fetch-Site':'same-origin',
#             'Sec-Fetch-User':'?1',
#             'Upgrade-Insecure-Requests':'1',
#             'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
#                 }
#     params={
#         'percent_type':'',
#         'start':f'{i*20}',
#         'limit':'20',
#         'status':'P',
#         'sort':'new_score',
#         'comments_only':'1',
#         'ck':'175A'
#     }
#     response=requests.get(f'https://movie.douban.com/subject/{id}/comments',params=params,cookies=cookies,headers=headers)
#     print('response.text type',type(response.json()))
#     #这里通过get请求获取的response返回的是application/json(源代码中可查),etree.HTML的参数需要html格式的文档,否则会报错
#     #故需要对response对象预处理,response.json()
#     html=etree.XML(response.json()['html'])
#     contents=html.xpath('//p/span/text()')
#     print('contents',contents)


# if __name__=='__main__':
#     df=pd.read_csv('Scrab_Stuff/Douban_Top250.csv',delimiter=',')
#     for i in range(5):
#         get_one_page_detail(df['id'],i)

def get_one_page_detail(id, i, percent_type):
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
    
    params = {
        'start': f'{20*i}',
    }
    response = requests.get(f'https://movie.douban.com/subject/{id}/reviews', params=params, cookies=cookies, headers=headers,allow_redirects=False)
    #print(f'https://movie.douban.com/subject/{id}/reviews',params)
    soup = BeautifulSoup(response.text,"lxml")
    contents = soup.find_all('div',class_='review-list')
    #print('--------------25---------------contents\n',contents)
    return contents

if __name__ == '__main__':
    df = pd.read_csv('Scrab_Stuff/Douban_Top250.csv',delimiter=',')
    data_list = []
    q='#豆瓣Top250电影详情页#'
    #df.shape[0]
    for i in range(5):
        items = df.iloc[i]#选取列表中的第i行
        id=items['id']
        data = pd.DataFrame()
        contents=[]
        labels = []
        for j in range(8+1):
            for percent_type in ['h', 'm', 'l']:
                lst = get_one_page_detail(id, j, percent_type)
                #print('-----12-----',type(lst),lst)
                contents.extend(lst)
                labels.extend([percent_type] * len(lst))
        data['content'] = contents
        data['label'] = labels
        data_list.append(data)
        print(data_list)
    df = pd.concat(data_list)
    df.to_csv(f'Scrab_Stuff/{q}.csv', index=False)
