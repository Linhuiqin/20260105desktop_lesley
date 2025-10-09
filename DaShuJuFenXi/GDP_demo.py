'''http://data.stats.gov.cn/
多Web浏览器都具有隐身模式，允许您在不在计算机上存储任何历史记录或缓存的情况下上网。
此外，此模式还将禁用所有扩展并删除您遇到的任何与扩展相关的问题。要在上启动隐身模式，
请点击右上角的“ 菜单”按钮，然后从菜单中选择“ 新建隐身窗口 ”。
2、或者，您只需按Ctrl + Shift + N即可打开新的隐身窗口。
国家数据网站是指国家统计局网站,该网站安全级别极高，只需要使用数字证书才可以对
网站直接安全信任预览。如果你打开网站提示“您与该网站的连接不是私密连接，存在安全隐患
----说要下载证书什么的,我直接点确认就可以登录了 


'''
from pyecharts.charts import Geo
import pandas as pd
from pyecharts import options as opts

#
frame=pd.read_csv('DaShuJuFenXi/AnnualbyProvince.csv',delimiter=',',skiprows=3,skipfooter=1,encoding='GBK')
#help(pd.read_csv)
# 该数据文件中的分隔符与默认分隔符不一致,指定分隔符为,就不报错了,表示以分割符分割数据----delimiter=';
# skiprows=3跳过前三行读取文件,不改变文件本身
print(frame)
# print('列索引',frame.index,'行索引为\n',frame.columns)
frame['Region']=['北京市','天津市','河北省','陕西省','内蒙古','辽宁省','吉林省','黑龙江省','上海市','江苏省','浙江省','安徽省','福建省','江西省','山东省','河南省','湖北省','湖南省','广东省','广西省','海南省','重庆市','四川省','贵州省','云南省','西藏省','陕西省','甘肃省','青海省','宁夏回族自治区','新疆省']
print(frame[['Region','2022']])
print(frame[['Region','2022']].values.tolist())#把获取到的数据由二维数组转化为一个列表


geo=Geo()
geo.add_schema(maptype='china')#指定地图为中国
geo.add('',frame[['Region','2022']].values.tolist())
geo.set_series_opts(label_opts=opts.LabelOpts(is_show=False))#没看出来有啥区别
geo.set_global_opts(visualmap_opts=opts.VisualMapOpts(max_=110000))
geo.render()#绘制地图,会生成一个render.html文件 居然还是个动态图 有点牛

