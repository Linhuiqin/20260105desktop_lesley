# #微博主体内容

# import requests
# import os
# from bs4 import BeautifulSoup
# import pandas as pd
# import json


# # 设置为自己的cookies
# # cookies = {
# #     'SINAGLOBAL': '1278126679099.0298.1694199077980',
# #     'SCF': 'ApDYB6ZQHU_wHU8ItPHSso29Xu0ZRSkOOiFTBeXETNm7k7YlpnahLGVhB90-mk0xFNznyCVsjyu9-7-Hk0jRULM.',
# #     'SUB': '_2A25IaC_CDeRhGeFO61AY8i_NwzyIHXVrBC0KrDV8PUNbmtAGLVLckW9NQYCXlpjzhYwtC8sDM7giaMcMNIlWSlP6',
# #     'SUBP': '0033WrSXqPxfM725Ws9jqgMF55529P9D9W5mzQcPEhHvorRG-l7.BSsy5JpX5KzhUgL.FoM7ehz4eo2p1h52dJLoI0qLxK-LBKBLBKMLxKnL1--L1heLxKnL1-qLBo.LxK-L1KeL1KzLxK-L1KeL1KzLxK-L1KeL1Kzt',
# #     'ALF': '1733137172',
# #     '_s_tentry': 'weibo.com',
# #     'Apache': '435019984104.0236.1701606621998',
# #     'ULV': '1701606622040:13:2:2:435019984104.0236.1701606621998:1701601199048',
# #     }
# cookies={'WBPSESS':'vLWAaMqi5WyKkkI1MDkl6jH14lGvCwfAXp4m92OPEJttgWJc-KDlaoD9WDuVXl-h_uxcYJeZM7NbjZBYP3hX8WqHKxILqg7LhsFJ6-hhp_5-j9B0V1Xaw3BvYclKGIXtoBDPo_DVWQv97Di749Zdwg==',
#          'XSRF-TOKEN':'_4peY-PEsbd_S30As-zkFwFD',
#          'PC_TOKEN':'1341a17e05',
#          'ALF':'1708421731',
#          'SUB':'_2A25IqJUyDeRhGeVN7FET8y7OzD6IHXVrx6j6rDV8PUJbkNAGLVXDkW1NTJAxeEifriJIDDOUx_kOYAJBsHhTvWHK',
#          'SUBP':'0033WrSXqPxfM725Ws9jqgMF55529P9D9WWMoAwVSAy9rZJpsd6oNYY15JpX5KzhUgL.Foe0S0eEe05ES0z2dJLoIpYLxKqL1--L1KMLxKqL1heLBK5LxKML1K5LBoB71K5R',
#          'ULV':'1705757054212:1:1:1:922023250317.9226.1705757054202:',
#          'SINAGLOBAL':'922023250317.9226.1705757054202',}


# def get_the_list_response(q='话题', n='1', p='页码'):
#     headers = {
#         'authority': 's.weibo.com',
#         'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
#         'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
#         'referer': 'https://s.weibo.com/weibo?q=%23%E6%96%B0%E9%97%BB%E5%AD%A6%E6%95%99%E6%8E%88%E6%80%92%E6%80%BC%E5%BC%A0%E9%9B%AA%E5%B3%B0%23&nodup=1',
#         'sec-ch-ua': '"Chromium";v="116", "Not)A;Brand";v="24", "Microsoft Edge";v="116"',
#         'sec-ch-ua-mobile': '?0',
#         'sec-ch-ua-platform': '"Windows"',
#         'sec-fetch-dest': 'document',
#         'sec-fetch-mode': 'navigate',
#         'sec-fetch-site': 'same-origin',
#         'sec-fetch-user': '?1',
#         'upgrade-insecure-requests': '1',
#         'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36 Edg/116.0.1938.69',
#     }
    
#     params = {
#         'q': q,
#         'nodup': n,
#         'page': p,
#     }
#     response = requests.get('https://s.weibo.com/weibo', params=params, cookies=cookies, headers=headers)
#     return response

# def parse_the_list(text):
#     soup = BeautifulSoup(text,'lxml')
#     divs = soup.select('div[action-type="feed_list_item"]')
#     lst = []
#     for div in divs:
#         mid = div.get('mid')
#         time = div.select('div.card-feed > div.content > div.from > a:first-of-type')
#         #print('time-------------',time)
#         if time:
#             time = time[0].string.strip()
#             #print('time[0].string.strip()',time)#结果想的跟我一样,
#         else:
#             time = None
#         p = div.select('div.card-feed > div.content > p:last-of-type')
#         if p:
#             p = p[0].strings
#             content = '\n'.join([para.replace('\u200b', '').strip() for para in list(p)]).strip()
#         else:
#             content = None
#         star = div.select('ul > li > a > button > span.woo-like-count')
#         print('star----------------',star)
#         if star:
#             star = list(star[0].strings)[0]
#             print('list(star[0].strings)[0]---------------',star)
#         else:
#             star = None
#         lst.append((mid, content, star, time))
#     df = pd.DataFrame(lst, columns=['mid', 'content', 'star', 'time'])
#     return df

# def get_the_list(q, p):
#     df_list = []
#     for i in range(1, p+1):
#         response = get_the_list_response(q=q, p=i)
#         if response.status_code == 200:
#             df = parse_the_list(response.text)
#             df_list.append(df)
#             print(f'第{i}页解析成功！', flush=True)
            
#     return df_list
    
# if __name__ == '__main__':
#     # 先设置cookie，换成自己的；
#     q = '#蔡徐坤#'
#     p = 1
#     df_list = get_the_list(q, p)
#     df = pd.concat(df_list)
#     df.to_csv(f'{q}.csv', index=False)

# # 居然真的可以,就这么成功了 有点神奇,就是设置一下cookie
'''以上是可以成功获取微博页面信息的代码,下面做一些测试'''

#微博主体内容

import requests
import os
from bs4 import BeautifulSoup
import pandas as pd
import json


# 设置为自己的cookies
# cookies = {
#     'SINAGLOBAL': '1278126679099.0298.1694199077980',
#     'SCF': 'ApDYB6ZQHU_wHU8ItPHSso29Xu0ZRSkOOiFTBeXETNm7k7YlpnahLGVhB90-mk0xFNznyCVsjyu9-7-Hk0jRULM.',
#     'SUB': '_2A25IaC_CDeRhGeFO61AY8i_NwzyIHXVrBC0KrDV8PUNbmtAGLVLckW9NQYCXlpjzhYwtC8sDM7giaMcMNIlWSlP6',
#     'SUBP': '0033WrSXqPxfM725Ws9jqgMF55529P9D9W5mzQcPEhHvorRG-l7.BSsy5JpX5KzhUgL.FoM7ehz4eo2p1h52dJLoI0qLxK-LBKBLBKMLxKnL1--L1heLxKnL1-qLBo.LxK-L1KeL1KzLxK-L1KeL1KzLxK-L1KeL1Kzt',
#     'ALF': '1733137172',
#     '_s_tentry': 'weibo.com',
#     'Apache': '435019984104.0236.1701606621998',
#     'ULV': '1701606622040:13:2:2:435019984104.0236.1701606621998:1701601199048',
#     }
cookies={'WBPSESS':'vLWAaMqi5WyKkkI1MDkl6jH14lGvCwfAXp4m92OPEJttgWJc-KDlaoD9WDuVXl-h_uxcYJeZM7NbjZBYP3hX8WqHKxILqg7LhsFJ6-hhp_5-j9B0V1Xaw3BvYclKGIXtoBDPo_DVWQv97Di749Zdwg==',
         'XSRF-TOKEN':'_4peY-PEsbd_S30As-zkFwFD',
         'PC_TOKEN':'1341a17e05',
         'ALF':'1708421731',
         'SUB':'_2A25IqJUyDeRhGeVN7FET8y7OzD6IHXVrx6j6rDV8PUJbkNAGLVXDkW1NTJAxeEifriJIDDOUx_kOYAJBsHhTvWHK',
         'SUBP':'0033WrSXqPxfM725Ws9jqgMF55529P9D9WWMoAwVSAy9rZJpsd6oNYY15JpX5KzhUgL.Foe0S0eEe05ES0z2dJLoIpYLxKqL1--L1KMLxKqL1heLBK5LxKML1K5LBoB71K5R',
         'ULV':'1705757054212:1:1:1:922023250317.9226.1705757054202:',
         'SINAGLOBAL':'922023250317.9226.1705757054202',}


def get_the_list_response(q='话题', n='1', p='页码'):
    # headers = {
    #     'authority': 's.weibo.com',
    #     'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    #     'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
    #     'referer': 'https://s.weibo.com/weibo?q=%23%E6%96%B0%E9%97%BB%E5%AD%A6%E6%95%99%E6%8E%88%E6%80%92%E6%80%BC%E5%BC%A0%E9%9B%AA%E5%B3%B0%23&nodup=1',
    #     'sec-ch-ua': '"Chromium";v="116", "Not)A;Brand";v="24", "Microsoft Edge";v="116"',
    #     'sec-ch-ua-mobile': '?0',
    #     'sec-ch-ua-platform': '"Windows"',
    #     'sec-fetch-dest': 'document',
    #     'sec-fetch-mode': 'navigate',
    #     'sec-fetch-site': 'same-origin',
    #     'sec-fetch-user': '?1',
    #     'upgrade-insecure-requests': '1',
    #     'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36 Edg/116.0.1938.69',
    # }
    
    headers={'user-agent':'Mozilla/5.0'}#跟请求头关系好像不大,就是cookie要有
    params = {
        'q': q,
        'nodup': n,
        'page': p,
    }
    response = requests.get('https://s.weibo.com/weibo', params=params, cookies=cookies, headers=headers)
    return response

def parse_the_list(text):
    soup = BeautifulSoup(text,'lxml')
    divs = soup.select('div[action-type="feed_list_item"]')
    lst = []
    for div in divs:
        mid = div.get('mid')
        time = div.select('div.card-feed > div.content > div.from > a:first-of-type')
        #print('time-------------',time)
        if time:
            time = time[0].string.strip()
            #print('time[0].string.strip()',time)#结果想的跟我一样,
        else:
            time = None
        p = div.select('div.card-feed > div.content > p:last-of-type')
        if p:
            p = p[0].strings
            content = '\n'.join([para.replace('\u200b', '').strip() for para in list(p)]).strip()
        else:
            content = None
        star = div.select('ul > li > a > button > span.woo-like-count')
        print('star----------------',star)
        if star:
            star = list(star[0].strings)[0]
            print('list(star[0].strings)[0]---------------',star)
        else:
            star = None
        lst.append((mid, content, star, time))
    df = pd.DataFrame(lst, columns=['mid', 'content', 'star', 'time'])
    return df

def get_the_list(q, p):
    df_list = []
    for i in range(1, p+1):
        response = get_the_list_response(q=q, p=i)
        if response.status_code == 200:
            df = parse_the_list(response.text)
            df_list.append(df)
            print(f'第{i}页解析成功！', flush=True)
            
    return df_list
    
if __name__ == '__main__':
    # 先设置cookie，换成自己的；
    q = '#蔡徐坤#'
    p = 1
    df_list = get_the_list(q, p)
    df = pd.concat(df_list)
    df.to_csv(f'Scrab_Stuff/{q}.csv', index=False)

#居然真的可以,就这么成功了 有点神奇,就是设置一下cookie