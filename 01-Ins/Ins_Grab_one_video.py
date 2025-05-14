
import requests,os,time,csv
import pandas as pd
import datetime

#根据传入URL地址 下载对应视频
def get_video(download_url):
        headers={
            'Cookie':'mid=ZbRZhwAEAAHX-ExEza_59YivKM5h; ig_did=16EFEECF-FE51-4047-9654-274FD4EBCE3C; ig_nrcb=1; datr=g1m0ZUXzMHLwgKxdTbr3AdQ9; csrftoken=Jh48kMEjk6XfshwBI0LbxhEbKloneeYv; ds_user_id=55013994038; ps_n=0; ps_l=0; shbid="5028\05455013994038\0541739167443:01f7e7afc087e5cc9f1c6e0b047557f37b0e57dcf527a3d07c7c961ee3d07669fb870a8d"; shbts="1707631443\05455013994038\0541739167443:01f7dbc909479a4fab292fdd220fbcabad7ed61a184359c2f2709b3500e1e45574ebbbaa"; sessionid=55013994038%3AOjQqJci07n0Cj7%3A25%3AAYcyzTt1YiDE9-PSQuLLyQldZyLc1Vnq9ANST7aSyw; rur="EAG\05455013994038\0541739172015:01f7e5ee55598bb3fe47b5492c8ee526f4d6c73368f38163f2c3feb2f8a926f1bf831e06"',
            'Dpr':'2',
            'Referer':'https://www.instagram.com/p/C3LTzqzPgSL/',
            'Sec-Ch-Prefers-Color-Scheme':'dark',
            'Sec-Ch-Ua':'"Not A(Brand";v="99", "Google Chrome";v="121", "Chromium";v="121"',
            'Sec-Ch-Ua-Full-Version-List':'"Not A(Brand";v="99.0.0.0", "Google Chrome";v="121.0.6167.85", "Chromium";v="121.0.6167.85"',
            'Sec-Ch-Ua-Mobile':'?0',
            'Sec-Ch-Ua-Model':'""',
            'Sec-Ch-Ua-Platform':'"macOS"',
            'Sec-Ch-Ua-Platform-Version':'"13.5.0"',
            'Sec-Fetch-Dest':'empty',
            'Sec-Fetch-Mode':'cors',
            'Sec-Fetch-Site':'same-origin',
            'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36',
            'Viewport-Width':'794',
                }
        cookies={
            'csrftoken':'Jh48kMEjk6XfshwBI0LbxhEbKloneeYv',
            'datr':'g1m0ZUXzMHLwgKxdTbr3AdQ9',
            'ds_user_id':'55013994038',
            'ig_did':'16EFEECF-FE51-4047-9654-274FD4EBCE3C',
            'ig_nrcb':'1',
            'mid':'ZbRZhwAEAAHX-ExEza_59YivKM5h',
            'ps_l':'0',
            'ps_n':'0',
            'rur':'"EAG\05455013994038\0541741938287:01f745d14e5e66d1f2a0ad892a0fb3f3261efde06194fad6cf7f790c48a6ca87a9de9fdd"',
            'sessionid':'55013994038%3AOjQqJci07n0Cj7%3A25%3AAYeM6s900B0qi76ZkU6tMRKQsBVORXbiblQUJU8uWHI',
            'shbid':'"5028\05455013994038\0541741938234:01f766b018a6af3f501f9d47bceee71bfc1b2fa92910bfa9fc3ba2e75ee9762865c30403"',
            'shbts':'"1710402234\05455013994038\0541741938234:01f72a7eac284ada4fa64779b67389a8a2c5da24a0b9afcaf1ebf496638aa50beaae6328"',

                  }
        proxies={'https':'http://127.0.0.1:58591'}
        key_word=download_url.split('/')[-2]
        params={'query_hash':'55a3c4bad29e4e20c20ff4cdfd80f5b4',
                'variables':'{"shortcode":"'+key_word+'"}',
                }
        
        path='Grab_Stuff/01-Ins/Ins_video/used_download_address.csv'
        #打开文件,读取里面的信息
        datas=pd.read_csv('Grab_Stuff/01-Ins/Ins_video/used_download_address.csv')
        download_continue=True
        l=len(datas)-1
        #循环遍历dataframe的值,判断是否有重复部分
        for i in range(l):
            if datas['视频下载地址后缀'][i]==key_word:
                print('已下载过,请勿重复下载!')
                download_continue=False
                break
        #如果判断出视频已下载过,则后面不执行
        if download_continue:
            response=requests.get('https://www.instagram.com/graphql/query',params=params,headers=headers,cookies=cookies,proxies=proxies)
            text=response.json()
            video_url=text.get('data').get('shortcode_media').get('video_url')
            pic_url=text.get('data').get('shortcode_media').get('display_resources')[-1].get('src')
            pic_height=text.get('data').get('shortcode_media').get('display_resources')[-1].get('config_height')
            pic_width=text.get('data').get('shortcode_media').get('display_resources')[-1].get('config_width')
            video_text=text.get('data').get('shortcode_media').get('edge_media_to_caption').get('edges')[0].get('node').get('text')
            owner=text.get('data').get('shortcode_media').get('owner').get('full_name')           
            #获取视频发布时间戳
            timestamp=text.get('data').get('shortcode_media').get('taken_at_timestamp')
            localtime = time.localtime(timestamp)
            video_time=time.strftime("%Y-%m-%d_%H%M%S",localtime)
            #获取电脑当前时间
            computer_current_time=datetime.datetime.now()
            computer_current_time=str(computer_current_time).replace(' ','-').split('.')[0]
            #设置下载路径
            download_path='Grab_Stuff/01-Ins/Ins_video/'+computer_current_time+owner+str(video_time).split('_')[0]
            #获取video_url的二进制内容 因为文件写入需要是二进制的
            video_content=requests.get(url=video_url,headers=headers,cookies=cookies,proxies=proxies).content
            #判断当前根目录存不存在，不存在就建立一个
            if not os.path.exists('Grab_Stuff/01-Ins/Ins_video'):
                os.mkdir('Grab_Stuff/01-Ins/Ins_video')
            with open(download_path+'.mp4',mode='wb') as f:
                f.write(video_content)
            #获取picture_url的二进制内容 因为文件写入需要是二进制的
            picture_content=requests.get(url=pic_url,headers=headers,cookies=cookies,proxies=proxies).content
            with open(download_path+'.jpg',mode='wb') as f:
                f.write(picture_content)
            print(f'{owner}!')
            #打开csv文件 写入已下载的地址后缀
            f=open(path,'a+',encoding='utf-8',newline="")
            csv_echo=csv.writer(f)
            csv_echo.writerow([key_word])
            f.close()
            print(f'{key_word}地址后缀已记录在{path}文件中!')

#这里输入想要下载的视频地址
download_url='https://www.instagram.com/reel/C_Nim1NuQcs/?utm_source=ig_web_copy_link&igsh=MzRlODBiNWFlZA=='
get_video(download_url)

#成功通过输入想要下载的视频地址,直接下载ins视频 找到里面的逻辑了 其实很简单 但一开始不熟练 我花了挺多时间去找的