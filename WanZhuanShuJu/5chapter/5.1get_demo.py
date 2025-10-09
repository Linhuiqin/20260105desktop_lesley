'''获取数据的几种方法'''
'''requets模块的get函数获取数据'''
import requests,re
import pandas as pd

def retrieve_dji_list():
    r=requests.get('http://money.cnn.com/data/dow30/')
    #这里正则表达式不太对,主要我也不知道具体要爬页面中哪个模块的数据再看吧
    search_pattern=re.compile('class="wsod_symbol">(.*?)<\/a>.*<span.*">(.*?)<\/span>.*\n.*class="wsod_str')
    dji_list_in_text=re.findall(search_pattern,r.text)
    dji_list=[]
    for item in dji_list_in_text:
        dji_list.append({'code':item[0],'name':item[1],'prce':float(item[2])})
    return dji_list
dji_list=retrieve_dji_list()
djidf=pd.DataFrame(dji_list)
print(djidf)
