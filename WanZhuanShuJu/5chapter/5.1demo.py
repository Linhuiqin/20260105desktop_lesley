'''获取数据的几种方法'''
import pandas as pd
'''有些网站提供了数据直接下载
csv文件指用逗号把值分割的一种纯文本文件,通常用于存放表格数据,默认用Excel打开
网站下载数据文件一般为csv,如何把它转为dataframe呢
用df=pd.read_csv('.csv')
print(df) df此时就是那个dataframe文件
里面有个sep参数,指明文件后缀名则可以读取其它类型文本文件
df.to_csv('...')向csv文件写入dataframe文件
pd.read_excel()把Excel文件读取为dataframe,参数shet_name=2指的是指定读第二张工作表
kaggle网站的datasets里有很多功能丰富的数据集供下载'''


'''API获取数据 获取的是已经清洗过的数据而不是网页源代码 
获取互联网上数据源中的数据 datareader是一个API函数 '''
import pandas_datareader.data as web
f=web.DataReader('AXP','stooq')
#从stooq网站来源获取美国运通公司近几年的股票历史行情数据
print(f.head(5))
'''国内著名的tushare第三方库也提供类似功能,也有很多其他免费和收费
    的API可以便捷获取多个领域的数据
    如果一个网站提供API供开发者使用,尽量考虑使用这种方式'''


'''直接使用一些用于数据分析挖掘和绘图模块中的内嵌的数据集或语料
两个经典模块sklearn nltk
sklearn是python中最有名的机器学习库,用于建模和学习
常用它们来进行一些测试和建模学习'''

#如何用sklearn模块获取经典的鸢尾花iris数据集
from sklearn import datasets
#print(dir(datasets))#查看里面可用方法
iris=datasets.load_iris()#获取iris数据
#print("iris数据\n",iris.data)
print("当中包含",iris.feature_names,"这些鸢尾花的属性")
print("当中包含",iris.data.shape[0],"朵鸢尾花数据,",iris.data.shape[1],"种鸢尾花属性")
print("当中包含\n",iris.target,"\n可以看到,一共包含3类鸢尾花,山鸢尾(setosa),变色鸢尾(versicolor),弗吉尼亚鸢尾(virginica).每类各50条记录,类别名称用0,1,2来表示")
#print("获取完整iris鸢尾花数据\n",iris)

'''自然语言处理工具包NLTK
    古腾堡 布朗 路透社等一些经典的语料库,worldnet字典,
    古腾堡-包含了古腾堡项目,电子文本档案的一小部分 包含了几万本免费的电子书'''
import nltk
nltk.set_proxy('')#说是要把代理的账号密码写入
nltk.download()#会打开nltk download下载器 corpora都是可以下载的语料库
