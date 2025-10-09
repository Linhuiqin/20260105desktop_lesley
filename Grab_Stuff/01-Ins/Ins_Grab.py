import requests
from pprint import pprint
headers={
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
cookies={
'dpr':'2',
'mid':'ZbRZhwAEAAHX-ExEza_59YivKM5h',
'ig_did':'16EFEECF-FE51-4047-9654-274FD4EBCE3C789Z',
'ig_nrcb':'1',
'datr':'g1m0ZUXzMHLwgKxdTbr3AdQ9',
'shbid':'"5028\05455013994038\0541737854697:01f713c2aa2eee11925840fac855173d51686a78934f56c8a496df85bde02b89d8e702d0"',
'shbts':'"1706318697\05455013994038\0541737854697:01f7645acaa8d99371d8e0f444abe2251cb7b7d115f4776f5a5d1f87c370ea4010a7df80"',
'csrftoken':'Jh48kMEjk6XfshwBI0LbxhEbKloneeYv',
'ds_user_id':'55013994038',
'sessionid':'55013994038%3AOjQqJci07n0Cj7%3A25%3AAYdDDUGiSoIva19Rzkevx0qBzueCg8PxuajxHpCZOw',
'rur':'"EAG\05455013994038\0541737855697:01f75c1b2a62161ed385db46d8f0a3089e0fab154f32fb5',
}

import urllib
import os
proxies={'https':'http://127.0.0.1:58591'}#乱换端口号运行结果又可以了,响应码是200
#从network获取的一个json地址 里面的内容其实也可以很好获取的,但是就是获取不到请求,因为是外网
url_viedo='https://www.instagram.com/graphql/query/?query_hash=55a3c4bad29e4e20c20ff4cdfd80f5b4&variables={%22shortcode%22:%22C2SPMMeoC3j%22}'
#这是我们想要获取的视频地址 就是点这个链接 会是一个网页的视频地址
#url_video='https://scontent.cdninstagram.com/v/t66.30100-16/10000000_777326797548073_5087188109236106488_n.mp4?efg=e30&_nc_ht=scontent-nrt1-2.cdninstagram.com&_nc_cat=101&_nc_ohc=_9hvDyxjZPsAX823VaQ&edm=AP_V10EBAAAA&ccb=7-5&oh=00_AfA7QxXamX_fFN4uqyiFpnLFXs5hApxrYA3PJbKbTbvC2A&oe=65B865B8&_nc_sid=2999b8'
response=requests.get(url_viedo,headers=headers,cookies=cookies,proxies=proxies)
response_text=response.json()
video_url=response_text.get('data').get('shortcode_media').get('video_url')
video_content=requests.get(url=video_url,headers=headers,cookies=cookies,proxies=proxies).content
#这个是获取video_url的二进制内容 因为文件写入需要是二进制的
print('----------------',response.status_code,video_url,'video_content\n',video_content)
if not os.path.exists('Grab_Stuff/Ins_video'):#判断当前根目录存不存在，不存在就建立一个
    os.mkdir('Grab_Stuff/Ins_video')
with open('Grab_Stuff/01-Inss/Ins_video/'+'01.mp4',mode='wb') as f:
    f.write(video_content)

#哦吼吼吼吼居然成功了,太开心了.直接就下载下来了,就是要有那个代理登录就行了 那?油管视频那不是?!
#目前这里只实现了单个视频链接地址的抓取,后面我想实现,比如某个博主主页的最近3条视频抓取
    
video_url='https://scontent-nrt1-2.cdninstagram.com/v/t50.2886-16/10000000_344552428495136_112050916860049254_n.mp4?_nc_ht=scontent-nrt1-2.cdninstagram.com&_nc_cat=108&_nc_ohc=XnhfkTwmeBQAX9VRI8L&edm=AP_V10EBAAAA&ccb=7-5&oh=00_AfBRxX3WNLfO3p2IXLosEUsVUVi2P6GCNUX6v5mNyC3t9A&oe=65B6A693&_nc_sid=2999b8'

'''主页第一个视频链接
https://www.instagram.com/graphql/query/?query_hash=55a3c4bad29e4e20c20ff4cdfd80f5b4&variables={%22shortcode%22:%22C2ajMduhUQM%22}
https://www.instagram.com/graphql/query/?query_hash=55a3c4bad29e4e20c20ff4cdfd80f5b4&variables={%22shortcode%22:%22C1eR79SvosM%22}'''

'''目前ins视频链接下载思路
比如这是一个你想下载的视频链接
https://www.instagram.com/reel/C2f1RLAyN6J/?utm_source=ig_web_copy_link
在这个链接里翻源代码,会找到这样一个链接地址
https://www.instagram.com/graphql/query/?query_hash=55a3c4bad29e4e20c20ff4cdfd80f5b4&variables={%22shortcode%22:%22C2f1RLAyN6J%22}
这个地址返回的是一个json数据
在这个json数据里面,的data下的shortcode_media的video_url就是可以下载的目标视频地址了
https://scontent.cdninstagram.com/v/t50.2886-16/10000000_389061383607113_6316779666529617822_n.mp4?_nc_ht=scontent-sin6-2.cdninstagram.com&_nc_cat=105&_nc_ohc=rHsUOKxHXk4AX9jestv&edm=AP_V10EBAAAA&ccb=7-5&oh=00_AfCjMg1gKu7BtdlWpw-S61JSsRPoxSHXJev052yAz-acvA&oe=65B7F226&_nc_sid=2999b8
其实就是确定shortcode值就可以了

'''