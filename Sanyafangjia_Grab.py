import urllib.request
from bs4 import BeautifulSoup
import requests
import csv,os

#获取翻页地址(前i页地址) 
def next_url(i):
    urls=[]
    url_sanya='https://hn.esf.fang.com/house-a016769/i31/'
    url_hainan='https://hn.esf.fang.com/house/i31/'
    for t in range(i):
        t=t+1
        urls.append('https://hn.esf.fang.com/house-a016769/i3'+str(t)+'/')#三亚的
        #urls.append('https://hn.esf.fang.com/house/i3'+str(t)+'/')#搜索海南的
    return urls

#根据给定的URL获取页面信息,返回html
def get_html(url_3):
     cookies={'unique_cookie':'U_v3vlehj6lq1zl2afe10d39hvv20lrrupro2*11',
            'login_username':'fang85721858460',
            'new_loginid':'128981123',
            '__utmt_t1':'1',
            'csrfToken':'cpY9WdIXp_5a63vXeLKxkWIQ',	
            '__utmt_t0':'1',
            '__utmt_t2':'1',
            'sfut':'1319AF2386D1E7FE2F81652A45044B08B5986515EDCA367A604F7B16642D5FDD71312B2570FC724A2F94F514AB0CEFBD8C41A18FD01F3858117E8D1503717C09812134EFC54C0D1A7F0ABB060CEDBD227882098813AFA27B23B876E545A1CC51',
            'token':'7463b1140b294d6abfe4beba546e05f3',
            '__utmz':'147393320.1706141138.2.2.utmcsr=search.fang.com|utmccn=(referral)|utmcmd=referral|utmcct=/',
            '__utma':'147393320.511598061.1706104755.1706104755.1706141138.2',
            '__utmc':'147393320',
            '__utmb':'147393320.8.10.1706141138',
            'g_sourcepage':'esf_fy%5Elb_pc',
            'city':'hn',
            'global_cookie':'v3vlehj6lq1zl2afe10d39hvv20lrrupro2',
            }
     #headers={'user-agent':'Mozilla/5.0'}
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
            }#获取这个地址里的信息请求头很重要
     response=requests.get(url_3,cookies=cookies,headers=headers)
     if response.status_code==200:
        html=response.text
        #print(html)
     else:
        print('response.status_code=======================',response.status_code)
     return html

#通过html文档获取该页评论,地址
import re
def get_text(html,i):
    soup=BeautifulSoup(html,"lxml")
    k=i*60
    houses_data=soup.find_all('dl',class_='clearfix')
    f=open('Myown_Stuff/Sanyafangjia.csv','a+',encoding='utf-8',newline="")
    csv_sanyafangjia=csv.writer(f)
    #标题只写一次 不参与循环
    if k<2:
        csv_sanyafangjia.writerow(['区域','位置','单价','总价','规格','平方数','层数','朝向','建成时间'])
    else:
        pass
    for house_data in houses_data:
        k=k+1
        danjia=house_data.select('dl.clearfix > dd.price_right > span:last-of-type')
        zongjia=house_data.select('dl.clearfix > dd.price_right > span:first-of-type > b')
        guige=house_data.select('dl.clearfix > dd > p.tel_shop')[0].text
        weizhi=house_data.select('dl.clearfix > dd >p.add_shop > span')
        weizhi2=house_data.select('dl.clearfix > dd >p.add_shop > a')
        #type(guige)--<class 'bs4.element.ResultSet'> 
        #type(guige[0])--<class 'bs4.element.Tag'>
        guige=re.sub(r"\s+", "", guige)#用re去掉字符串中的空格
        guiges=guige.split('|')#对字符串进行分割
        weizhi1=weizhi[0].string.split('-')
        weizhi2=re.sub(r"\s+","",weizhi2[0].string)#用re去掉字符串中的空格
        print(k,weizhi1[0],weizhi1[1]+weizhi2,danjia[0].string,zongjia[0].string+'万',guiges[0],guiges[1],guiges[2],guiges[3],guiges[4])
        csv_sanyafangjia.writerow([weizhi1[0],weizhi1[1]+weizhi2,danjia[0].string,zongjia[0].string+'万',guiges[0],guiges[1],guiges[2],guiges[3],guiges[4]])
    f.close()
        
    
  
url_sanya='https://hn.esf.fang.com/house-a016769/i31/'
url_hainan='https://hn.esf.fang.com/house/i31/'
urls=next_url(80)
p=0
#如果文件存在,先删除
if os.path.exists('Scrab_Stuff/Sanyafangjia.csv'):
    os.remove('Scrab_Stuff/Sanyafangjia.csv')
for url in urls:
    get_text(get_html(url_sanya),p)
    p=p+1


'''搜三亚的最多只能获取340条 因为我搜的这个词条信息只有6页
   搜海南的 一共79页,算下来是4740,实际爬取4381条数据'''