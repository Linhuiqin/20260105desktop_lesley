'''
网上找的代码,想用来下载B站视频,结果可以!!!!
事情经过是这样的.一开始返回412请求错误.然后我去更改cookies,也就是请求头.但是依旧返回412错误.然后我又换回
原来下载下来的请求头,结果就可以了.
比如你要下载的B站网页视频链接是这样的
https://www.bilibili.com/festival/zuihoushike?bvid=BV1zeV6zbE59&spm_id_from=333.1387.homepage.video_card.click
那么就无法下载
你找到的视频链接必须是
https://www.bilibili.com/video/BV1BTXkYXEjK/?spm_id_from=333.1387.homepage.video_card.click&vd_source=388a831825e2feba2bccac97eccbf706
这种video,后面再跟的是bvid,即BV1BTXkYXEjK
该程序实现的原理是,利用专门的API接口https://api.bilibili.com/x/web-interface/view?bvid={bvid}",获取对应的cid,然后里面会存储视频链接,
获取到了之后就可以直接下载
'''

import requests
import json
import re
import os
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Referer": "https://www.bilibili.com/"
}
headers1={
 
    "_uuid":"5AEBC8CE-5DCE-4D26-C3D8-9F3B69F10EE3527229infoc",
    "b_lsid":"10B32CCEB_196C7CDFA35",
    "b_nut":"1747052706",
    "bili_jct":"c691010b5e53c7bf7c4f18e7a5aa1570",
    "bili_ticket":"eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NDczMTE5NDQsImlhdCI6MTc0NzA1MjY4NCwicGx0IjotMX0.ViUGz8fEZ7z4N05LhwNwm0-UfLLVjafT5aGrczEtM7Y",""
    "bili_ticket_expires":"1747311884",	
    "bp_t_offset_1188263922":"1066072442633453568",
    "buvid_fp":"b51911afc8a55d346bf0f1caa0e0f8bb",
    "buvid3":"B826F24A-9E7F-2AD2-8C63-AFB4556AFD5006522infoc",
    "buvid4":"9E972194-7EB5-5E8D-9FEB-BF84F7283CF907034-025051220-0uWr7gYx5dpga6W6Y1FrMw%3D%3D",
    "CURRENT_FNVAL":"4048",
    "DedeUserID":"1188263922",
    "DedeUserID__ckMd5":"b042b4e58aeea29c",
    "rpdid":"|(ummmku)|m|0J'u~R~|lk~Rl",
    '"SESSDATA':"af6884cc%2C1762604726%2Cf0715%2A51CjB7dwA9n9X4NTJ-kvII8R2l4lv21qhWU1mcQUBuPFxfyROBH6T_67yQxnVImRnriZgSVjFSdGpPMi1xQ0dqa25BcXM2WjMwdkhMczhuSlBWSzNuX2kzWXJBTk5PNTlDZHBPRi10MVFBaVl4OG9ZZ0VzYm9MTGJmSERTRUFvdC1zRWtHeVljWUF3IIEC",
    "sid":"54c1m8m6"

}
def get_cid(bvid):
    """获取视频cid"""
    api_url = f"https://api.bilibili.com/x/web-interface/view?bvid={bvid}"#专门的API接口
    response = requests.get(api_url, headers=headers)
    #print(response.text,"response----------------")
    data = json.loads(response.text)
    #print(data,"data------------------")
    return data['data']['cid'],data['data']['title']
def get_video_url(bvid, cid):
    """获取视频下载地址"""
    params = {
        "bvid": bvid,
        "cid": cid,
        "qn": "80",  # 视频质量参数
        "fnval": "16"  # 获取dash格式
    }
    url = "https://api.bilibili.com/x/player/playurl"
    response = requests.get(url, params=params, headers=headers)
    data = json.loads(response.text)
    return data['data']['dash']['video'][0]['baseUrl']
def download_video(url, filename):
    """下载视频文件"""
    with requests.get(url, headers=headers, stream=True) as r:
        r.raise_for_status()
        with open(filename, 'wb') as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
if __name__ == "__main__":
 #   bvid = "BV1wx41157Sw"  # 示例视频ID
    bvid="BV1GXZAY7EWe"
    cid = get_cid(bvid)#这里cid的类型为不可变数组tuble
    #print("cid是",cid,type(cid),"-----------------------")
    video_url = get_video_url(bvid, cid[0])
    path="/Users/linzhiying/Downloads/家教/"
    download_video(video_url,path+str(cid[1])+ ".mp4")
    print("视频下载完成")


#https://www.bilibili.com/video/BV12TQGY7EJR/?spm_id_from=333.1387.homepage.video_card.click&vd_source=388a831825e2feba2bccac97eccbf706
#https://www.bilibili.com/video/BV1Av411v7QC?spm_id_from=333.788.recommend_more_video.0&vd_source=388a831825e2feba2bccac97eccbf706
#https://www.bilibili.com/video/BV1GXZAY7EWe/?spm_id_from=333.1387.homepage.video_card.click&vd_source=388a831825e2feba2bccac97eccbf706