import urllib.request
from bs4 import BeautifulSoup
from bs4 import UnicodeDammit
import requests

'''这里练习循环获取几个城市的天气数据
'''

def gethtml2(url):
    headers={'user-agent':'Mozilla/5.0'}
    req=urllib.request.Request(url_weather,headers=headers)
    data=urllib.request.urlopen(req)
    data=data.read()
    #print("type genhtml2",type(data))
    #print(type(data))
    dammit=UnicodeDammit(data,["utf-8","gbk"])
    data=dammit.unicode_markup
    #print(type(data))
    return data

def gethtml3(url):
    try:
        resp=urllib.request.urlopen(url)
        data=resp.read()
        return data.decode()
    except Exception as err:
        print(err)


url_weathers=["http://www.weather.com.cn/weather/101310101.shtml",
              "http://www.weather.com.cn/weather/101230108.shtml",
              "http://www.weather.com.cn/weather/101310201.shtml"
              ]
fobj=open("tianqidata.csv","wt",encoding="utf-8")
fobj.write("data,weather,hightemp,lowtemp"+"\n")
for url_weather in url_weathers:
    #print(url_weather)
    data=gethtml2(url_weather)
    #print(data)
    soup=BeautifulSoup(data,"lxml")
    cityname=soup.select("div[class='crumbs fl'] span")[2].text
    fobj.write("城市名称:"+","+cityname+"\n")
    #print("城市名称:",cityname)
    lis=soup.select("ul[class='t clearfix'] li")
    for li in lis:
        date=li.select('h1')[0].text
        wea=li.select("p[class='wea']")[0].text
        hightem=li.select('span')[0].text
        lowtem=li.select('i')[0].text
        fobj.write(date+","+wea+","+hightem+","+"/"+lowtem+"\n")
        #print(date,wea,hightem,'/',lowtem)
fobj.close()
    
