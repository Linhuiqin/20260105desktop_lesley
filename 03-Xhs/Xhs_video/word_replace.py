#实现打开指定txt文件,把文件中的所有回车符号替换成逗号分隔符.然后写入到一个新的txt文件中

urls='/Users/linzhiying/Downloads/'
with open(urls+'5月9日.txt','r',encoding='utf-8') as f:
    content=f.read().replace('\n',',')
content=','.join(open(urls+'5月9日.txt','r').read().splitlines())
#这步作用是把末尾多余的逗号去掉.有点不太理解,研究下

with open(urls+'output.txt','w',encoding='utf-8') as f:
    f.write(content)
#备注- with语句自动处理文件关闭,避免资源泄漏