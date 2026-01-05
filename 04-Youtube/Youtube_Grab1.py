
import requests,os,re,json
from tqdm import tqdm
headers={
        'Cookie':'HSID=Aj7vA2AohxRpJjH8L; SSID=AbAh3IPCBIkpvQwmb; APISID=fa4qCXzwgikbrrRR/AKX9qk6PMJlqY9lqw; SAPISID=2Df_iq2eXvTot4RS/AqrPgQxWh4V57vO9s; __Secure-1PAPISID=2Df_iq2eXvTot4RS/AqrPgQxWh4V57vO9s; __Secure-3PAPISID=2Df_iq2eXvTot4RS/AqrPgQxWh4V57vO9s; LOGIN_INFO=AFmmF2swRQIhAJ20TdApvqP-9mu3TxtE8j1_eeuYZv8Li0MTJGKqYKu5AiBqSJjHKkz1bg2tthdGzgRX24k4I785CjJw30VVcxJYTA:QUQ3MjNmd01GRXJyN2VmdThRcEV1UVgyemMwdVpSam5SYUFIcnc5X19hLVlHbV9rVDNIRDEzRmhNOGNNZGF3NURocG83UmhsSXBDRWdYZ2NzV0hyNWRfaEs1cHJaTzZzcmRoejZxS2FGUmhnX25hYlhkMlFRa08wZVFVNnBTSFI0UWhtT1NOYnlONzEtUzd6SFhLemtveFhmby1HOFJmcERB; VISITOR_PRIVACY_METADATA=CgJKUBIEGgAgNg%3D%3D; VISITOR_INFO1_LIVE=lLnZDdt4-LE; VISITOR_PRIVACY_METADATA=CgJKUBIEGgAgNg%3D%3D; SID=g.a000ggiirpTO1HKWm7thCMT1IY02uqaauVFv55fjC1b6hl2FcrrqHqbwd2nZBFx09zrkZG7UewACgYKAeASAQASFQHGX2MivOj7iI_PVSx75TNMHZ3DSRoVAUF8yKqYJBe18cIJ5qx9U6nvITIf0076; __Secure-1PSID=g.a000ggiirpTO1HKWm7thCMT1IY02uqaauVFv55fjC1b6hl2FcrrqGOfnYI1Ro8RTrYv1LNXOqAACgYKASQSAQASFQHGX2MirLH2kSFqV_QIbD09UMwXtRoVAUF8yKpmjTjaGaZuOxTDU8lf_n8H0076; __Secure-3PSID=g.a000ggiirpTO1HKWm7thCMT1IY02uqaauVFv55fjC1b6hl2FcrrqvzRioDihL9PRbiu5y6MULAACgYKAfASAQASFQHGX2MigtCaWGoRtRHUjQqconQZRhoVAUF8yKokGEtr_Drtqb-PWtR7X61r0076; YSC=saNn9pUt5tU; __Secure-1PSIDTS=sidts-CjEBYfD7Z5Dpo0HtEQnaJDIwKJkpSZJ5pPml_z1r3WVTMQk5cF4rZbOEvKSbIXiVlntLEAA; __Secure-3PSIDTS=sidts-CjEBYfD7Z5Dpo0HtEQnaJDIwKJkpSZJ5pPml_z1r3WVTMQk5cF4rZbOEvKSbIXiVlntLEAA; PREF=f6=40000000&f7=4100&tz=Asia.Shanghai&f4=4000000&f5=20000; SIDCC=ABTWhQEaWVKhv2ZnlrR3Yx0eXPoM9MEOlAchtcw66wcurFrDGyWZsRZtE8uB9-ceSuCuaNrjYg; __Secure-1PSIDCC=ABTWhQFnrivKXZsrj0ewmQnFAX6HlIJ6lD2y94Pe1ujAdwFsmddSmiCi5afcuvahDoCqhTh5_Tc; __Secure-3PSIDCC=ABTWhQGox5Vc0sMtBcGyToqg1-qbvQPQvfDJyJqJHgL9dpxeQuqT-SEgmi86tgJTeIjeMQAYrw',
        'Sec-Ch-Ua':'"Chromium";v="122", "Not(A:Brand";v="24", "Google Chrome";v="122"',
        'Sec-Ch-Ua-Arch':'"x86"',
        'Sec-Ch-Ua-Bitness':'"64"',
        'Sec-Ch-Ua-Full-Version':'"122.0.6261.57"',
        'Sec-Ch-Ua-Full-Version-List':'"Chromium";v="122.0.6261.57", "Not(A:Brand";v="24.0.0.0", "Google Chrome";v="122.0.6261.57"',
        'Sec-Ch-Ua-Mobile':'?0',
        'Sec-Ch-Ua-Model':'""',
        'Sec-Ch-Ua-Platform':'"macOS"',
        'Sec-Ch-Ua-Platform-Version':'"13.5.0"',
        'Sec-Ch-Ua-Wow64':'?0',
        'Sec-Fetch-Dest':'document',
        'Sec-Fetch-Mode':'navigate',
        'Sec-Fetch-Site':'same-origin',
        'Sec-Fetch-User':'?1',
        'Service-Worker-Navigation-Preload':'true',
        'Upgrade-Insecure-Requests':'1',
        'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
        'X-Client-Data':'CJG2yQEIorbJAQipncoBCKbsygEIlaHLAQiGoM0BCN/rzQEI3ezNAQjl7M0BCJv0zQEI6/fNAQi2+c0BCM/8zQEI6/zNAQiT/c0BGPbJzQEYyvjNAQ==',
        'Decoded':'message ClientVariations // Active client experiment variation IDs.repeated int32 variation_id = [3300113, 3300130, 3313321, 3323430, 3330197, 3362822, 3372511, 3372637, 3372645, 3373595, 3374059, 3374262, 3374671, 3374699, 3374739];// Active client experiment variation IDs that trigger server-side behavior.repeated int32 trigger_variation_id = [3368182, 3374154];',
        }
cookies={
        'APISID':'fa4qCXzwgikbrrRR/AKX9qk6PMJlqY9lqw',
        'HSID':'Aj7vA2AohxRpJjH8L',
        'LOGIN_INFO':'AFmmF2swRQIhAJ20TdApvqP-9mu3TxtE8j1_eeuYZv8Li0MTJGKqYKu5AiBqSJjHKkz1bg2tthdGzgRX24k4I785CjJw30VVcxJYTA:QUQ3MjNmd01GRXJyN2VmdThRcEV1UVgyemMwdVpSam5SYUFIcnc5X19hLVlHbV9rVDNIRDEzRmhNOGNNZGF3NURocG83UmhsSXBDRWdYZ2NzV0hyNWRfaEs1cHJaTzZzcmRoejZxS2FGUmhnX25hYlhkMlFRa08wZVFVNnBTSFI0UWhtT1NOYnlONzEtUzd6SFhLemtveFhmby1HOFJmcERB',
        'PREF':'f6=40000000&f7=4100&tz=Asia.Shanghai&f4=4000000&f5=20000',
        'SAPISID':'2Df_iq2eXvTot4RS/AqrPgQxWh4V57vO9s',
        'SID':'g.a000ggiirpTO1HKWm7thCMT1IY02uqaauVFv55fjC1b6hl2FcrrqHqbwd2nZBFx09zrkZG7UewACgYKAeASAQASFQHGX2MivOj7iI_PVSx75TNMHZ3DSRoVAUF8yKqYJBe18cIJ5qx9U6nvITIf0076',
        'SIDCC':'ABTWhQFnXOdfwg8LtDMiq3d9T7GEinMV7V4xD6RG_BU2JQBlxMc1Xq6HozNf-O6g49DnZVE7XQ',
        'SSID':'AbAh3IPCBIkpvQwmb',
        'VISITOR_INFO1_LIVE':'lLnZDdt4-LE',
        'VISITOR_PRIVACY_METADATA':'CgJKUBIEGgAgNg%3D%3D',
        'VISITOR_PRIVACY_METADATA':'CgJKUBIEGgAgNg%3D%3D',
        'YSC':'saNn9pUt5tU',
        '__Secure-1PAPISID':'2Df_iq2eXvTot4RS/AqrPgQxWh4V57vO9s',
        '__Secure-1PSID':'g.a000ggiirpTO1HKWm7thCMT1IY02uqaauVFv55fjC1b6hl2FcrrqGOfnYI1Ro8RTrYv1LNXOqAACgYKASQSAQASFQHGX2MirLH2kSFqV_QIbD09UMwXtRoVAUF8yKpmjTjaGaZuOxTDU8lf_n8H0076',
        '__Secure-1PSIDCC':'ABTWhQHSlyWEYPf1hOOiq3VtLZ8VJ4tOonyJMuX2k1E7ZA0XJLHiNKPzQyc5lpqbPs5QyrEt6-s',
        '__Secure-1PSIDTS':'sidts-CjEBYfD7Z5YU3Ullxth1o_x6Ri6I3XHAjEpuQK0ycEZ1Jj48sk-Oy-_KzCwioqp29JAuEAA',
        '__Secure-3PAPISID':'2Df_iq2eXvTot4RS/AqrPgQxWh4V57vO9s',
        '__Secure-3PSID':'g.a000ggiirpTO1HKWm7thCMT1IY02uqaauVFv55fjC1b6hl2FcrrqvzRioDihL9PRbiu5y6MULAACgYKAfASAQASFQHGX2MigtCaWGoRtRHUjQqconQZRhoVAUF8yKokGEtr_Drtqb-PWtR7X61r0076',
        '__Secure-3PSIDCC':'ABTWhQFmrlfu-UQQQrJg7awNmG9AEzqDiA5qHVO__BOF-WUl7CL7-MMDQ8Hor0xkGJ6OZTcy_Q',
        '__Secure-3PSIDTS':'sidts-CjEBYfD7Z5YU3Ullxth1o_x6Ri6I3XHAjEpuQK0ycEZ1Jj48sk-Oy-_KzCwioqp29JAuEAA',
                }
cookies={'__Secure-3PAPISID':'CAk5yhGRD1g7Pk3r/A8PnCttfMqaDGE9Fs',
         '__Secure-3PSID':'g.a000wwiirlfPqddf-9JMU-ckCol9S9lReKU1Ajh9GQIaQ8WY1Evn2KoCdbTncxrLqLFJzv4BxwACgYKAasSARQSFQHGX2Mi2WPPK16T0ZIF95CXgMF35hoVAUF8yKqzofwL4vmXr3w6bTq8ZfYi0076',
         '__Secure-3PSIDCC':'AKEyXzXKb7gm5FSvWl_AxKDm0B7B3OveG8QR_v7ogqr4LVgy1uNASuNSu_p5DlYyYt6K00PbOg',
         '__Secure-3PSIDTS':'sidts-CjIBjplskA4xlH2hzewPw12_xmLWPicyDtHEn2NYSbqc1ginCU36Pu8LfgafC4xl5K6LuhAA',
         '__Secure-ROLLOUT_TOKEN':'CL-L0uDRkrHXlAEQlPCL0omYjAMYmaTR9Z-ujQM%3D',
         'APISID':'5yPYAgfXQIBKzxJN/APRiWia61fxxyF9DE',
         'HSID':'A29PnnTrl1FoEtwnz',
         'LOGIN_INFO':'AFmmF2swRQIhAJ1QP0eMJbYMbGvibumiH8GMAW_Yus8bS6GNhkRuUqsiAiBO7Xn2psREXe5RYcSaZmmND8Sq3oRfqMgwfa046W2fhg:QUQ3MjNmdy0tSktTOHJTcU5UM2tLaWdmSFViZ2NzVS1NUlBhOWQwei1hbUpqZ3QxZDAwV2hCRjJka3ZPZkJrU01fc0RrVXBuRlZuY0NIOTRpRzR3c0hyNFRrUXFUY0lnckFjaVdSTVdlOWNsSWdzaC11bHhnTGoxQXVSWlhIX3dGOEJ2c2RqV3lHVUlubUpZZS0xTjlUX0JfNWpWNTRvY2xn',
         'PREF':'f4=4000000&f6=40000000&tz=Asia.Shanghai&f7=100',
         'SAPISID':'CAk5yhGRD1g7Pk3r/A8PnCttfMqaDGE9Fs',
         'SID':'g.a000wwiirlfPqddf-9JMU-ckCol9S9lReKU1Ajh9GQIaQ8WY1EvnFweJ4wMqFeSKjL6UPqeFFAACgYKAUcSARQSFQHGX2MiUu8PrTO7T7OTOXbL-ERsPhoVAUF8yKq_kEswZN7jUmbIf5weYfWF0076',
         'SIDCC':'AKEyXzWO30enwWcGAqZ0FX8a-ORkBrN8EKKbqiUf7SGIQJPO0TS0pYMx-_AWtr0oRavhD2vpBQ',
         'SSID':'Atwrmy-xG_XNLMY_O',
         'VISITOR_INFO1_LIVE':'G-cj8G0b3jw',
         'VISITOR_PRIVACY_METADATA':'CgJVUxIEGgAgHQ%3D%3D',
         'YSC':'Oh4gqmn6LFs'
}
proxies={'https':'http://127.0.0.1:58591'}
original_url='https://www.youtube.com/watch?v=Z_ikDlimN6A&t=134s'
original_url2='https://www.youtube.com/watch?v=aMcjxSThD54'
response=requests.get(original_url2,headers=headers,cookies=cookies,proxies=proxies)
print('response-------',response)
response_text=response.text#因为返回的是html格式的文件
url_text=re.findall('var ytInitialPlayerResponse = (.*?);var',response_text)#是个list格式
json_dict=json.loads(url_text[0])#转化为json格式
print(url_text)
video_url=json_dict['streamingData']['formats'][0]['url']
video_url2=json_dict['streamingData']['adaptiveFormats']
video_title=json_dict['videoDetails']['title']
video_title=re.sub('[\\/:*?"<>|\\n]','',video_title)
video_title=video_title.replace(' ','')#去掉字符串中的空格
i=0
for v in video_url2:
        print('v-----------',i,v['url'],'\n')
        i=i+1
'''video_url为带音频但分辨率低
video_url2[0]['url']为无声但高清的
video_url2[17]['url']最后一个为那个音频'''
#video_content=requests.get(video_url2[0]['url'],headers=headers,cookies=cookies,proxies=proxies).content
#设置进度条
print('=============1============')
video_content=requests.get(video_url2[0]['url'],headers=headers,cookies=cookies,proxies=proxies,stream=True).content
print('=============1============')
filesize=int(video_content.headers.get("Content-Length"))
video_pbar=tqdm(total=filesize) 
print('=============1============')
if not os.path.exists('Grab_Stuff/04-Youtube/Video_download'):#判断当前根目录存不存在，不存在就建立一个
   os.mkdir('Grab_Stuff/04-Youtube/Video_download')
print('=============2============')
with open('Grab_Stuff/04-Youtube/Video_download/'+video_title+'fromYoutube'+'.mp4',mode='wb') as f:
   print('=============3============')
   for video_chunk in video_content.iter_content(1024*1024*2):
      f.write(video_chunk)
      video_pbar.set_description(f'正在下载{video_title}视频中...')
      video_pbar.update(1024*1024*2)
   video_pbar.set_description('下载完成!')
   video_pbar.close()
#又没弄是因为 发现好像现在有很多工具可以直接下载
#但其实我还是应该要研究自己去下载,以及把这个字幕下载下来
#下载等很久,还不知道是不能下载还是下载慢,有必要搞个进度条
#搞了进度条也没用 根本就是没反应 怎么速度这么慢,是爬取太频繁了么
#20250514更新,没成功过.之前那个文件夹的视频是B站下载的
#20250519尝试下载新的油管视频,结果respond200,也返回Jason页面,但是获取视频地址一直获取不到