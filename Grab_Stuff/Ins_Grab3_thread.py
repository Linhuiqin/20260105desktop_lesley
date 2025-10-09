import requests
from pprint import pprint
import urllib
import urllib.parse
import os,csv,json,time
import threading
headers1={
    'authority':'www.instagram.com',
    'method':'GET',
    'path':'/graphql/query/?query_hash=55a3c4bad29e4e20c20ff4cdfd80f5b4&variables={%22shortcode%22:%22C2SPMMeoC3j%22}',
    'scheme':'https',
    'Accept':'*/*',
    'Accept-Encoding':'gzip, deflate, br',
    'Accept-Language':'zh-CN,zh;q=0.9',
    'Cookie':'dpr=2; mid=ZbRZhwAEAAHX-ExEza_59YivKM5h; ig_did=16EFEECF-FE51-4047-9654-274FD4EBCE3C; ig_nrcb=1; datr=g1m0ZUXzMHLwgKxdTbr3AdQ9; shbid="5028\05455013994038\0541737854697:01f713c2aa2eee11925840fac855173d51686a78934f56c8a496df85bde02b89d8e702d0"; shbts="1706318697\05455013994038\0541737854697:01f7645acaa8d99371d8e0f444abe2251cb7b7d115f4776f5a5d1f87c370ea4010a7df80"; csrftoken=Jh48kMEjk6XfshwBI0LbxhEbKloneeYv; ds_user_id=55013994038; sessionid=55013994038%3AOjQqJci07n0Cj7%3A25%3AAYdDDUGiSoIva19Rzkevx0qBzueCg8PxuajxHpCZOw; rur="EAG\05455013994038\0541737855697:01f75c1b2a62161ed385db46d8f0a3089e0fab154f32fb5105fffa76e7548de0124d82cc"',
    'Dpr':'2',
    'Referer':'https://www.instagram.com/p/C2SPMMeoC3j/',
    'Sec-Ch-Prefers-Color-Scheme':'dark',
    'Sec-Ch-Ua':'"Not_A Brand";v="8", "Chromium";v="120", "Google Chrome";v="120"',
    'Sec-Ch-Ua-Full-Version-List':'"Not_A Brand";v="8.0.0.0", "Chromium";v="120.0.6099.234", "Google Chrome";v="120.0.6099.234"',
    'Sec-Ch-Ua-Mobile':'?0',
    'Sec-Ch-Ua-Model':'""',
    'Sec-Ch-Ua-Platform':'"macOS"',
    'Sec-Ch-Ua-Platform-Version':'"13.5.0"',
    'Sec-Fetch-Dest':'empty',
    'Sec-Fetch-Mode':'cors',
    'Sec-Fetch-Site':'same-origin',
    'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Viewport-Width':'441',
    }
headers={
'Cookie':'dpr=2; mid=ZbRZhwAEAAHX-ExEza_59YivKM5h; ig_did=16EFEECF-FE51-4047-9654-274FD4EBCE3C; ig_nrcb=1; datr=g1m0ZUXzMHLwgKxdTbr3AdQ9; shbid="5028\05455013994038\0541737854697:01f713c2aa2eee11925840fac855173d51686a78934f56c8a496df85bde02b89d8e702d0"; shbts="1706318697\05455013994038\0541737854697:01f7645acaa8d99371d8e0f444abe2251cb7b7d115f4776f5a5d1f87c370ea4010a7df80"; csrftoken=Jh48kMEjk6XfshwBI0LbxhEbKloneeYv; ds_user_id=55013994038; sessionid=55013994038%3AOjQqJci07n0Cj7%3A25%3AAYdlkykZUW0dd8mTJCth0a32H3yJmIdpSONA8dZmJg; rur="EAG\05455013994038\0541737903645:01f7237fbbf6b17f0c3138cf06e96a23099c3ee4d3c61e5d4ca17807547c9390834aaf25"',
'Dpr':'2',
'Referer':'https://www.instagram.com/lukas_foiling_club/',
'Sec-Ch-Prefers-Color-Scheme':'dark',
'Sec-Ch-Ua':'"Not_A Brand";v="8", "Chromium";v="120", "Google Chrome";v="120"',
'Sec-Ch-Ua-Full-Version-List':'"Not_A Brand";v="8.0.0.0", "Chromium";v="120.0.6099.234", "Google Chrome";v="120.0.6099.234"',
'Sec-Ch-Ua-Mobile':'?0',
'Sec-Ch-Ua-Model':'""',
'Sec-Ch-Ua-Platform':'"macOS"',
'Sec-Ch-Ua-Platform-Version':'"13.5.0"',
'Sec-Fetch-Dest':'empty',
'Sec-Fetch-Mode':'cors',
'Sec-Fetch-Site':'same-origin',
'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
'Viewport-Width':'815',
'X-Asbd-Id':'129477',
'X-Csrftoken':'Jh48kMEjk6XfshwBI0LbxhEbKloneeYv',
'X-Ig-App-Id':'936619743392459',
'X-Ig-Www-Claim':'hmac.AR0jgiq7h-LiwKX_TfsvjCYcOevi4S5_IwDdUH0FjD1V5Gke',
'X-Requested-With':'XMLHttpRequest',
}
# headers={
# 'authority':'graph.instagram.com',
# 'method':'POST',
# 'path':'/logging_client_events',
# 'scheme':'https',
# 'Accept':'*/*',
# 'Accept-Encoding':'gzip, deflate, br',
# 'Accept-Language':'zh-CN,zh;q=0.9',
# 'Content-Length':'15191',
# 'Content-Type':'application/x-www-form-urlencoded',
# 'Origin':'https://www.instagram.com',
# 'Referer':'https://www.instagram.com/',
# 'Sec-Ch-Ua':'"Not_A Brand";v="8", "Chromium";v="120", "Google Chrome";v="120"',
# 'Sec-Ch-Ua-Mobile':'?0',
# 'Sec-Ch-Ua-Platform':'"macOS"',
# 'Sec-Fetch-Dest':'empty',
# 'Sec-Fetch-Mode':'cors',
# 'Sec-Fetch-Site':'same-site',
# 'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
# 'X-Asbd-Id':'129477',
# }
cookies={
'csrftoken':'Jh48kMEjk6XfshwBI0LbxhEbKloneeYv',
'sessionid':'55013994038%3AOjQqJci07n0Cj7%3A25%3AAYdlkykZUW0dd8mTJCth0a32H3yJmIdpSONA8dZmJg',
'shbts':'"1706318697\05455013994038\0541737854697:01f7645acaa8d99371d8e0f444abe2251cb7b7d115f4776f5a5d1f87c370ea4010a7df80"',
'rur':'"EAG\05455013994038\0541737955467:01f7a721ab63fceb7b915b19a16d31d77b5df70d39a344da65282040610d0bf4fbc187c8"',
'shbid':'"5028\05455013994038\0541737854697:01f713c2aa2eee11925840fac855173d51686a78934f56c8a496df85bde02b89d8e702d0"',
'ig_nrcb':'1',
'datr':'g1m0ZUXzMHLwgKxdTbr3AdQ9',
'ds_user_id':'55013994038',
'ig_did':'16EFEECF-FE51-4047-9654-274FD4EBCE3C',
'mid':'ZbRZhwAEAAHX-ExEza_59YivKM5h',
'dpr':'2',

}
proxies={'https':'http://127.0.0.1:51837'}

#通过传入的username,获取该账户主页简介,粉丝人数和关注人数,
def get_user_info(username):
    params_username={
        'username':f'{username}',
    }
    response_userid=requests.get('https://www.instagram.com/api/v1/users/web_profile_info',params=params_username,headers=headers,cookies=cookies,proxies=proxies)
    text=response_userid.json()
    #还可获取fbid,eimu_id,
    id=text.get('data').get('user').get('id')
    full_name=text.get('data').get('user').get('full_name')
    #主页介绍
    biography=text.get('data').get('user').get('biography')
    #print('---------2---------',type(biography))
    #关注人数
    edge_follow=text.get('data').get('user').get('edge_follow').get('count')
    #print('---------3---------',edge_follow)
    #粉丝数
    edge_followed_by=text.get('data').get('user').get('edge_followed_by').get('count')
    #print('---------4---------',edge_followed_by)
     #互相关注人数
    edge_mutual_followed_by=text.get('data').get('user').get('edge_mutual_followed_by').get('count')
    #总共发送的作品数
    posted_media_num=text.get('data').get('user').get('edge_owner_to_timeline_media').get('count')
    #category_enum
    category_enum=text.get('data').get('user').get('category_enum')
    #print('request get result////////////',id,full_name,username,biography,edge_follow,edge_followed_by,edge_mutual_followed_by,posted_media_num)
    user_info=[username,id,full_name,biography,edge_follow,edge_followed_by,edge_mutual_followed_by,posted_media_num,category_enum]
    return user_info

#通过传入的userid获取该账号的关注人的所有id 成功!(最后一页没获取好,需要再修改一下代码)
#就是运行很慢,是能都爬取下来,最后一页出了些错误,我估计是URL的问题
def get_follow_id(start,userid,max_id):
    '''
    https://www.instagram.com/api/v1/friendships/54029009104/following/?count=12&max_id=12
    https://www.instagram.com/api/v1/friendships/54029009104/following/?count=12&max_id=24'''
    params_follow={
            'count':'12',
            'max_id':f'{max_id}',
    }
    response_follow=requests.get(f'https://www.instagram.com/api/v1/friendships/{userid}/following',params=params_follow,headers=headers,cookies=cookies,proxies=proxies)
    text_follow=response_follow.json()
    try:
        f=open(f'Grab_Stuff/{username}_follow_list.csv','a+',encoding='utf-8',newline="")
        csv_follow_list=csv.writer(f)
        if start==1:
            csv_follow_list.writerow(['用户名','用户ID','用户全名','主页介绍','关注人数','粉丝数','互相关注人数','已发作品数','账户标签'])
        for i in range(12):
            follow_username=text_follow.get('users')[i].get('username')
            all_media_count=text_follow.get('users')[i].get('all_media_count')
            next_max_id=text_follow.get('next_max_id')
            follow_user_info=get_user_info(follow_username)
            #print(,'\nfollow_username',follow_username)
            csv_follow_list.writerow(follow_user_info)
        f.close()
        print('写入第'+str(start)+'页ID')
    except Exception as err:
        print('写入有误',err)
    return next_max_id
if __name__=='__main__':
    #username='lukas_foiling_club'
    username='wavestealer_foilclub'
    #userid='54029009104'
    #userid='1459520476'
    i=1
    A=time.time()
    id=get_user_info(username)[1]
    follow_num=get_user_info(username)[4]
    max_id=0
    #关注人数和ID用来获取该账号列表中的所有关注人ID,
    print('!!!!!!!!!!!!!!!follow_num and id',follow_num,follow_num//12+1,id)
    for i in range(follow_num//12):
        if i==0:
            max_id=12
        max_id=get_follow_id(i+1,max_id,id)
    B=time.time()
    print('结束抓取进程!共用时',B-A)
        
#根据输入的账户抓取成功wavestealer_foilclub,抓取该账号关注的所有人数的基本信息
#抓取最后两页总是报错,我知道问题在哪,但是有点不想改