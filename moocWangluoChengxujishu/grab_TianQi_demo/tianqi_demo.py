import urllib.request
from bs4 import BeautifulSoup
from bs4 import UnicodeDammit
import requests

'''url_weather="http://www.weather.com.cn/weather1d/101310101.shtml"
r=requests.get(url_weather)
r.encoding=r.apparent_encoding
r2=r.text
备注:用上面这个get的方法获取到的网页链接,有很多内容好像获取不到.但是用下面urllib这个方法就可以
有点神奇,具体原因要再研究
url_weather="http://www.weather.com.cn/weather/101310101.shtml"
headers={'user-agent':'Mozilla/5.0'}
req=urllib.request.Request(url_weather,headers=headers)
data=urllib.request.urlopen(req)
data=data.read()
print(type(data))
#dammit=UnicodeDammit(data,["utf-8","gbk"])
#data=dammit.unicode_markup这两行又好像是可有可无
print(type(data))'''



def gethtml(url):#原来单独写的时候又获取不到想要的内容,现在写一块倒行,奇怪
   r=requests.get(url)
   r.encoding=r.apparent_encoding
   r2=r.text 
   print("type genhtml",type(r2))
   print(r2)
   return r2

def gethtml2(url):
    headers={'user-agent':'Mozilla/5.0'}
    req=urllib.request.Request(url_weather,headers=headers)
    data=urllib.request.urlopen(req)
    data=data.read()
    print("type genhtml2",type(data))
    #print(data)
    #dammit=UnicodeDammit(data,["utf-8","gbk"])
    #data=dammit.unicode_markup
    return data
    #print(type(data))

def gethtml3(url):
    try:
        resp=urllib.request.urlopen(url)
        data=resp.read()
        return data.decode()
    except Exception as err:
        print(err)

#try:
url_weather="http://www.weather.com.cn/weather/101230108.shtml"
url_weather1="http://www.weather.com.cn/weather/101310101.shtml"
data=gethtml2(url_weather)
#data=gethtml2(url_weather)
soup=BeautifulSoup(data,"lxml")
lis=soup.select("ul[class='t clearfix'] li")
for li in lis:
    date=li.select('h1')[0].text
    wea=li.select("p[class='wea']")[0].text
    hightem=li.select('span')[0].text
    lowtem=li.select('i')[0].text
    print(date,wea,hightem,'/',lowtem)
    
    
