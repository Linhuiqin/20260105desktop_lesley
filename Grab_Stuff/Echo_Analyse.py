import pandas as pd
import matplotlib.pyplot as plt

#读取本地csv文件 转为dataframe
datas=pd.read_csv('Scrab_Stuff/Echo_comment.csv',delimiter=',')
data=datas.iloc[:,[0,4]]#选择第1和4列,不改变原数组
#print('以把csv文件转化为framework格式',data.shape,data.columns,data)
data_sam=data.sample(3)#从数据中取样

#百度API 评论情感倾向分析
from aip import AipNlp
appid="47764817"
apikey="11NVsRIvPb8oMvn1T4sdMQLm"
secretkey="fHrekMPHMlBLYQnP2V9neT4cW4E83nYz"
client=AipNlp(appid,apikey,secretkey)
#通过传入的数据 分析计算其情感值
def get_sent_baidu(data):
   return_data = client.sentimentClassify(data)
   #print('return_data:',return_data)
   items = return_data.get('items')  
   #print('items:',items)
   if items:
       return items[0]['positive_prob']#返回获取的情感值

#这段注释的原因是不想它反复计算,消耗百度AI免费可用的额度
#data['sent_baidu'] = data['评论内容'].apply(get_sent_baidu)#对评论内容做情感值计算 并把计算值返回到数组中
#data.to_csv('Scrab_Stuff/Echo_commentdata.csv',index=False)
#print(data_sam,'------------',data)

'''把评论里面提及的嘉宾名字为统计依据,把涉及到各嘉宾的评论标记并按列保存,
data['评论内容'].str.contains(value)---这个方法好,匹配'评论内容'属性下的所有内容(看是否是mapping的字段重复),返回布尔值
然后再计算关于各嘉宾评价的平均值--这个功能我喜欢'''
#读取上面生成的评论值表格数据
data=pd.read_csv('Scrab_Stuff/Echo_commentdata.csv',delimiter=',')
mapping={'nvzhu':'女主|主角|聋哑人','manwei':'漫威','jinbin':'金|金并','yemoxia':'夜魔侠'}
for key,value in mapping.items():
    #print('======================================',key,'==',value,'==',data['评论内容'].str.contains(value))
    data[key]=data['评论内容'].str.contains(value)#把属性为nvzhu这些的添加在data后面
#print('!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!',data.loc[data[key],'sent_baidu'])#loc就是获取里面的某些行列 获取属性为sent_baidu的那一列 还有一列是?
print('!!!!!!!!!!!!!!!!!!!对sent_baidu求均值!!!!!!!!!!!!!!!!',data.loc[data[key],'sent_baidu'].mean())#对sent_baidu求均值
#sent_baidu_ave=data.loc[data[key],'sent_baidu'].mean()#表示对其中一个字段的情感值做均值计算
average_value=pd.Series({key:data.loc[data[key],'sent_baidu'].mean() for key in mapping.keys()})
print('++++++++++++++对得到的最终值average_value排序+++++++++++++++++\n',average_value.sort_values())#对得到的最终值average_value排序
# print(data.iloc[[1,2,3],:])

average_value.sort_values().plot.barh()
plt.show()

print(data.sample(5))