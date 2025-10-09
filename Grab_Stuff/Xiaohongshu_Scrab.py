#网页端分析借口数据实现
#点击手机客户端右上角分享按钮,复制链接
import requests
import json
from pprint import pprint
def get_pages(page_id,cursor):
    cookies={'xsecappid':'sns-topic',
            'galaxy.creator.beaker.session.id':'1706241099271005833015',
            'access-token-creator.xiaohongshu.com':'customer.ares.AT-d1ef2b87bb3f4704a09cfc1cfc2d98d1-f8a42b26dfe0425eb5ab44f7e4aff585',
            'x-user-id-creator.xiaohongshu.com':'619321540000000010008c7f',
            'customer-sso-sid':'65b32c4bf200000000000001',
            'galaxy_creator_session_id':'JdyWFGGYqzkwBzUbcAMkkf6kb0qSuwJSAl0G',
            'customerClientId':'174458677772182',
            'a1':'18d43e4a0c2hd0lquh1ydy30wb9n2td9qa72853gn30000116542',
            'gid':'yYf4qd40WiAiyYf4qd40802qSJxf81A7xyvfWkIvq8EDjJq8IJ9fjY888yyK24J8DjYWj0Jj',
            'webId':'64a72b6c85df2d14e56d186e4681f381',
            }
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
    params={
        'page_size':'6',
        'sort':'hot',
        'page_id':f'{page_id}',
        'cursor':f'{cursor}',
        'sid':'',
    }
    response=requests.get('https://www.xiaohongshu.com/web_api/sns/v3/page/notes',params=params,cookies=cookies,headers=headers)
#'https://www.xiaohongshu.com/web_api/sns/v3/page/notes?page_size=6&sort=hot&page_id=5a438d9c80008606617207ae&cursor=&sid='
#'https://www.xiaohongshu.com/web_api/sns/v3/page/notes?page_size=6&sort=hot&page_id=5a438d9c80008606617207ae&cursor=N649PzAVVUpmJJ6CRzuCA4OVR7hyad-VF3nhxF0ueXM&sid='
#'https://www.xiaohongshu.com/web_api/sns/v3/page/notes?page_size=6&sort=hot&page_id=5a438d9c80008606617207ae&cursor=eqaTCP1DIf51oAucpq0b6-CjPNNgdwYNFa3MX__KgmY&sid='
#'https://www.xiaohongshu.com/web_api/sns/v3/page/notes?page_size=6&sort=hot&page_id=5a438d9c80008606617207ae&cursor=-ua9BjyYMObzBq2e8MtLIn-hUj6ZGsVgC_2PH2DSXBI&sid='
    get_text=json.loads(response.text)
    cursor=get_text.get('data').get('cursor')
    #print('cuorsor-------------',cursor)  
    pprint(get_text)
    for i in range(6):
        title=get_text.get('data').get('notes')[i].get('title')
        print(title)
if __name__=='__main__':
    cursor=''
    page_id='5a438d9c80008606617207ae'
    get_pages(page_id,cursor)