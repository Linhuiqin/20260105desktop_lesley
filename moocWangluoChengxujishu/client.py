import urllib.request
print(22222222)
url="http://127.0.0.1:5000"
a=urllib.request.urlopen(url)
b=a.read()
html=b.decode()
print(html)