import requests
import urllib.request

url_waihui="https://fx.cmchina.com/hq"
res_waihui=requests.get(url_waihui,headers={'user-agent':'Mozilla/5.0'},verify=False)
print(res_waihui.text)

#resp=urllib.request.urlopen(url_waihui)
#print(type(resp.read().decode()))