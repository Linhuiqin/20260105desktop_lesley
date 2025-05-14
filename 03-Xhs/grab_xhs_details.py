'''打印可以直接出来页面数据，再加上上图第一行，我大致确定详情页应该是采用了服务端渲染
 Server Side Rendering 简称 SSR) 技术，
即在服务端就把网页内容渲染好了，浏览器直接获取渲染好的 HTML 这有利于缩短首屏加载时间和搜索引擎优化 SEO
而浏览器渲染  Client Side Rendering 简称 CSR 浏览器需要先加载后端返回的 HTML 和 JavaScript
然后渲染网页，耗时肯定比 SSR 长，
而且由于搜索引擎爬虫可以直接读取服务器端生成的 HTML 因此 SSR 对 SEO 较为友好，有利于搜索引擎收录，
又因为小红书网页版是采用 Vue 这种数据驱动视图的前端框架开发，就更有必要采用 SSR 来做 SEO 了，
这就是为什么经常能在浏览器中搜索到小红书社区的笔记的原因，学以致用了有木有。
SSR 对搜索引擎爬虫友好，当然也就对一般的爬虫友好，这就是为什么 requests.get 能直接请求到数据的原因。'''


import requests,os

#url1这里输入小红书笔记链接即可,用于获取小红书笔记内容,标题,获赞数量.由于我找不到它的视频链接.
#目前办法是手动在mp4_url中添加视频地址.直接在开发者选项中network中找到.mp4后缀的视频地址,可以很轻松找到
headers = {
    'authority': 'www.xiaohongshu.com',
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'zh-CN,zh;q=0.9,en-CN;q=0.8,en;q=0.7,es-MX;q=0.6,es;q=0.5',
    'cache-control': 'max-age=0',
    'sec-ch-ua': '"Not_A Brand";v="8", "Chromium";v="120", "Google Chrome";v="120"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
}
url1='https://www.xiaohongshu.com/explore/68021cfe000000001c031d17?app_platform=ios&app_version=8.82&share_from_user_hidden=true&xsec_source=app_share&type=video&xsec_token=CBinY_Tv8JltUrFCiG0Su00Ht34-_NlwpplaynmKgAivI=&author_share=1&xhsshare=CopyLink&shareRedId=N0wzMDY6RkA2NzUyOTgwNjY0OTc7S0xA&apptime=1747053721&share_id=4f4a15cc4d8f46d18ce69039ca2f19a0'
response = requests.get(url=url1, headers=headers)

# print(response.text)

from lxml import etree
html = etree.HTML(response.text)
#这里是获取笔记标题和内容
title = html.xpath('//meta[@name="og:title"]/@content')[0].strip()
content = html.xpath('//meta[@name="description"]/@content')[0].strip()
image_url_list = html.xpath('//meta[@name="og:image"]/@content')
image_date = html.xpath('//meta[@name="og:date"]/@content')
print('1'+title,'\n'+'2', content,'\n'+'3', image_url_list,'\n'+'4',image_date)

#这里是获取笔记的获赞数
comment_cnt = html.xpath('//meta[@name="og:xhs:note_comment"]/@content')[0].strip()
like_cnt = html.xpath('//meta[@name="og:xhs:note_comment"]/@content')[0].strip()
collect_cnt = html.xpath('//meta[@name="og:xhs:note_collect"]/@content')[0].strip()
print('5'+comment_cnt,'\n'+'6', like_cnt, '\n','7'+collect_cnt)
#为什么数据是 10+ 呢，因为请求的 headers 没带登录凭证信息 cookie，带上 cookie 请求就能获取到具体数字。
#如果请求很频繁，使用高匿名代理也是理所当然的。

#这里是下载视频步骤
mp4_url="https://sns-video-al.xhscdn.com/stream/1/110/114/01e80211f01aa581010370019648798cfc_114.mp4"
#获取video_url的二进制内容 因为文件写入需要是二进制的
video_content=requests.get(mp4_url,headers=headers).content
#设置下载路径
download_path_xhs='/Users/linzhiying/Grab_Stuff/03-Xhs/Xhs_video/'+title.split('_')[0]
#判断当前根目录存不存在，不存在就建立一个
if not os.path.exists('/Users/linzhiying/Grab_Stuff/03-Xhs/Xhs_video'):
    os.mkdir('/Users/linzhiying/Grab_Stuff/03-Xhs/Xhs_video')
with open(download_path_xhs+'.mp4',mode='wb') as f:
    f.write(video_content)
#小结-原来就是有个正确请求头就可以爬取数据了./Users/linzhiying/Grab_Stuff/03-Xhs