#爬取某个特定博主,前一天发的所有原创博文,生成一个csv文档,发送到我的微信文件传输助手上

'''注意事项-用手机端的地址爬取,网页源代码的逻辑要简单很多
           cookie一定要更换,不然就爬取不出来网页数据'''

url='https://weibo.com/u/1727858283'
import requests
import json
import datetime,time
#所有博文地址
first_page='https://weibo.com/ajax/statuses/mymblog?uid=1727858283&page=1&feature=0'
fxxxxxanye='https://weibo.com/ajax/statuses/mymblog?uid=1727858283&page=2&feature=0&since_id=5008400183722520kp2'
#所有原创博文地址
original_first_page='https://weibo.com/ajax/statuses/searchProfile?uid=1727858283&page=1&hasori=1&endtime=1709654400'
sdddddddddddince_id='https://weibo.com/ajax/statuses/searchProfile?uid=1727858283&page=3&hasori=1&endtime=1709654400'

#根据传入的页面数i,uid博主个人ID,抓取单页19条原创博文
def get_one_page(uid,i):
    cookies={
        'ALF':'1712202593',
        'ALF':'1712202594',
        'SINAGLOBAL':'922023250317.9226.1705757054202',
        'SUB':'_2A25I4uYwDeRhGeBG61US-C7JzT2IHXVrnmf4rDV_PUNbm9AbLXDdkW9NQuSoW1Du-nqL7XwxRQLXBfyGtAuTUa15',
        'SUB':'_2A25I4uYxDeRhGeBG61US-C7JzT2IHXVrnmf5rDV8PUJbkNAbLVnckW1NQuSoWwvzr11c0hSyL7KHs5qGhIOOuybg',
        'SUBP':'0033WrSXqPxfM725Ws9jqgMF55529P9D9WhE6mLV_6nwu1j2gsv_9ef65JpX5KzhUgL.FoqRehM01h5fSo22dJLoIEBLxKqLBo5LBoBLxKMLB.qLB.eLxKBLBo.L12zLxK-LB--LBoqt	',
        'SUBP':'0033WrSXqPxfM725Ws9jqgMF55529P9D9WhE6mLV_6nwu1j2gsv_9ef65JpX5KzhUgL.FoqRehM01h5fSo22dJLoIEBLxKqLBo5LBoBLxKMLB.qLB.eLxKBLBo.L12zLxK-LB--LBoqt',
        'ULV':'1709590381613:3:1:1:6164742268577.55.1709590381610:1706109619076',
        'WBPSESS':'Ca8Djt1nht7oC7DBkbL7t2VhEd_jcWmOsgLNGOj59fiVHwb3ovaWjbonN9Q6rwnO5TC1_Z69WzeKhTU_huc15bkAqnCjduoPUjmIF1GhwX226jVR0WXcffdHwfvcAriJDvYF8yKhcTHw1eIN_UnlAA==',
        'XSRF-TOKEN':'xpCam5foWeUlA4LA_0HQcQVu',
        'wb_view_log':'1792*11202',
        }
    #根据当前时间返回第二天0点0分的时间戳timestamp
    computer_current_time=datetime.datetime.now()
    computer_current_time=str(computer_current_time).split(' ')[0].split('-')
    a=datetime.datetime(int(computer_current_time[0]),int(computer_current_time[1]),int(computer_current_time[2])+1,0,0,0,0)
    now_timestamp=datetime.datetime.timestamp(a)

    params={'uid':uid,
            'page':i,
            'hasori':1,
            'endtime':int(now_timestamp)}
    print('page=',i+1)
    response=requests.get('https://weibo.com/ajax/statuses/searchProfile?uid=1727858283', params=params,cookies=cookies)
    #response=requests.get(sdddddddddddince_id,cookies=cookies)
    if response.status_code==200:
        go_on=True
        text=json.loads(response.text)
        data_lists=text.get('data').get('list')
        k=1
    
        for data_list in data_lists:  
            created_at=data_list.get('created_at')
            created_date=created_at.split(' ')
            print(type(created_date[2]),type(computer_current_time[2]))
            if created_date[2]==computer_current_time[2]:
                dada=data_list.get('text_raw')
                mblogid=data_list.get('mblogid')
                mblog_url=f'https://weibo.com/1727858283/{mblogid}'
                print(f'这是第{k+(i-1)*19}条博文,发布时间为{created_at},该博文链接地址为:\n{mblog_url}\n内容为:\n{dada}\n')
                k=k+1
            else:
                print('不是今天发布的博文,不爬了!')
                go_on=False
                break     
    else:
        print(f'网页解析有误,响应码为-{response.status_code}')

for i in range(9):
    print(f'第{i+1}页数据加载中...')
    get_one_page('1727858283',i)
        