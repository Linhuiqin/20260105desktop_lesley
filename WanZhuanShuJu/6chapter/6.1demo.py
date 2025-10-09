'''本节主要关注数据分布特征和内在规律
基于pandas模块中的统计,matplotlib和pandas模块中的绘图函数
实现基本的数据特征分析'''

#统一数据格式 比如一个是int一个是float
from sklearn import datasets
import pandas as pd
import matplotlib.pyplot as plt
iris=datasets.load_iris()
iris_df=pd.DataFrame(iris.data)
iris_df.columns=iris.feature_names
iris_df['target']=iris.target

iris_df.target#int类型
iris_df.target.astype(float)#转化成float类型


'''分布分析 用直方图和计算分布值着两种不同的方式来对同一数据进行分析 结果是一致的'''
iris_df.iloc[:,0]#选择第0个属性 花萼sepal length长度
#plt.hist(iris_df.iloc[:,0],30,color='c')#区域分成等宽的30份
#plt.show()#150条记录被放进30个箱子里 每个等宽数据范围内属性的个数即为纵坐标

import scipy
print("函数返回卡方分布统计和关联的p值\n",scipy.stats.normaltest(iris_df.iloc[:,0],axis=0))
#对数据的每一列做正态性检验 如果p值大于0.05,则满足正态分布;小于则不满足

'''定性数据分布分析 用饼图和计算分布值这两种不同的方式来对统一数据进行分析 结果是一致'''
#比如不知道鸢尾花150个数据被分为了3类
print("可以看到数据类别的分布,各是50个\n",iris_df.target.value_counts())
#画饼图
#iris_df.target.value_counts().plot(kind='pie')
#plt.show()

'''统计量分析
    均值体现数据的集中趋势 但如果数据中有很大或很小的值 则体现不出.mean()
    中位数.median()
    标准差体现数据与均值的离散程度.越小,则这些数值相对接近平均值.std()
    四分位距 包含原始数据一半,值越大说明数据的变异程度越大.quantile(),默认值为0.5即中位数
    .quantile([0.25,0.75])
    四分位数是上四分位-下四分位
    用.describe()获取的值去相减就会得到'''

'''相关分析 散点图
    就是看散点图 正相关还是负相关 还是说是非线性相关'''
x=[item[0] for item in iris.data]#选出鸢尾花数据的第0个属性
y=[item[2] for item in iris.data]#选出第2个属性

plt.scatter(x[:50],y[:50],color='red')
plt.scatter(x[50:100],y[50:100],color='green')
plt.scatter(x[100:],y[100:],color='blue')
plt.legend(loc='best')
#plt.show()

'''相关系数 Pearson相关系数
    相关系数r大于0正相关 小于0负相关 等于0不相关 绝对值r=1完全线性相关'''
print("相关系数的值\n",iris_df.iloc[:,[0,1,4]].corr())
print("第0个属性和目标属性target之间的皮尔逊相关系数\n",iris_df['target'].corr(iris_df.iloc[:,0]))
#画热力图
import seaborn as sns
sns.heatmap(iris_df.iloc[:,[0,1,4]].corr(),annot=True,fmt='.1f',cmap='rainbow')
plt.show()