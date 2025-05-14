import requests
import os
from bs4 import BeautifulSoup
import pandas as pd
import json


# 设置为自己的cookies
cookies={'WBPSESS':'vLWAaMqi5WyKkkI1MDkl6jH14lGvCwfAXp4m92OPEJttgWJc-KDlaoD9WDuVXl-h_uxcYJeZM7NbjZBYP3hX8WqHKxILqg7LhsFJ6-hhp_5-j9B0V1Xaw3BvYclKGIXtoBDPo_DVWQv97Di749Zdwg==',
         'XSRF-TOKEN':'_4peY-PEsbd_S30As-zkFwFD',
         'PC_TOKEN':'1341a17e05',
         'ALF':'1708421731',
         'SUB':'_2A25IqJUyDeRhGeVN7FET8y7OzD6IHXVrx6j6rDV8PUJbkNAGLVXDkW1NTJAxeEifriJIDDOUx_kOYAJBsHhTvWHK',
         'SUBP':'0033WrSXqPxfM725Ws9jqgMF55529P9D9WWMoAwVSAy9rZJpsd6oNYY15JpX5KzhUgL.Foe0S0eEe05ES0z2dJLoIpYLxKqL1--L1KMLxKqL1heLBK5LxKML1K5LBoB71K5R',
         'ULV':'1705757054212:1:1:1:922023250317.9226.1705757054202:',
         'SINAGLOBAL':'922023250317.9226.1705757054202',}

# 开始页码，不用修改
page_num = 0

def get_content_1(uid, mid, the_first=True, max_id=None):
   headers = {
      'authority': 'weibo.com',
      'accept': 'application/json, text/plain, */*',
      'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
      'client-version': 'v2.43.30',
      'referer': 'https://weibo.com/1762257041/NiSAxfmbZ',
      'sec-ch-ua': '"Chromium";v="116", "Not)A;Brand";v="24", "Microsoft Edge";v="116"',
      'sec-ch-ua-mobile': '?0',
      'sec-ch-ua-platform': '"Windows"',
      'sec-fetch-dest': 'empty',
      'sec-fetch-mode': 'cors',
      'sec-fetch-site': 'same-origin',
      'server-version': 'v2023.09.08.4',
      'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36 Edg/116.0.1938.69',
      'x-requested-with': 'XMLHttpRequest',
      'x-xsrf-token': 'F2EEQZrINBfzB2HPPxqTMQJ_',
   }
   
   params = {
      'is_reload': '1',
      'id': f'{mid}',
      'is_show_bulletin': '2',
      'is_mix': '0',
      'count': '20',
      'uid': f'{uid}',
      'fetch_level': '0',
      'locale': 'zh-CN',
   }
   
   if not the_first:#第一次请求里面没有 flow 和 max_id 这两个参数 只要不是第一次都要加上这个请求
      params['flow'] = 0
      params['max_id'] = max_id
   else:
      pass
   response = requests.get('https://weibo.com/ajax/statuses/buildComments', params=params, cookies=cookies, headers=headers)
   return response



def get_once_data(uid, mid, the_first=True, max_id=None):

   respones_1 = get_content_1(uid, mid, the_first, max_id)
   print('---------------------respones_1.json()',respones_1)
   df = pd.DataFrame(respones_1.json()['data'])
   max_id = respones_1.json()['max_id']
   return max_id, df


if __name__ == '__main__':
   # 先在上面设置cookies
   # 设置好了再进行操作
   
   # 自定义
   name = '#华为发布会#'
   uid = '2610806555'
   mid = '4914095331742409'
   page = 3
   
   # 初始化
   df_list = []
   max_id = ''
   
   for i in range(page):
      if i == 0:#获取第一页
          max_id, df = get_once_data(uid=uid, mid=mid)
      else:#获取后几页
          max_id, df = get_once_data(uid=uid, mid=mid, the_first=False, max_id=max_id)
      if df.shape[0] == 0 or max_id == 0:
          break
      else:
          print('===============df',df)
          df_list.append(df)#直接弄成data frame格式写入
         #  print(f'第{i}页解析完毕！max_id:{max_id}')
   
   df = pd.concat(df_list).astype(str).drop_duplicates()
   df.to_csv(f'Scrab_Stuff/{name}.csv', index=False)

#真牛,真的就是修改一下cookie就可以用,真牛逼