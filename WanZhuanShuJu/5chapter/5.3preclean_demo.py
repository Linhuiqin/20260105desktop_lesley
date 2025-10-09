'''数据预处理之数据清理 
    数据探索包括-检查数据错误 了解数据分布特征和内在规律
    数据预处理-数据清理data cleaning
             数据集成data integration
             数据变换data transformation
             数据规约data reduction
数据采集后绝大多数时候是不能直接使用的,数据当中往往存在不完整 噪声 维数太多
单位不一致等各种情况
数据预处理工作通常要占到数据分析和挖掘整个过程等一半以上'''

#缺失值的检测和处理
'''如果记录中缺失的属性多,或关键属性缺失的话,可以考虑直接删除这样的记录
除了删除以外,最常用的方法就是填充
缺失值填充-固定值,均值,中位数/众数,上下数据,插值函数,最可能的值
比如工资数据缺失,可以用社会平均工资填充
插值函数比如拉格朗日插值函数
用最近邻或回归法建模计算最有可能的值'''
import pandas as pd
import matplotlib.pyplot as plt

quotesdf_nan=pd.read_csv('WanZhuanShuJu/5chapter/AXP_NaN.csv',index_col='Date')#把data设为这个dataframe的index
print(quotesdf_nan)#文件中缺失值在dataframe中显示的是nan
print("判断是否有空数据 有的话为true\n",quotesdf_nan.isnull())
quotesdf_nan.dropna(how='all')
#inplace表示是否要直接更改原始对象 默认值false不更改
#axis默认值0或index,表示删除含缺失值的行
#axis为1或者colums,表示删除含缺失值的列
#how默认值any,表示只要行或列中包含缺失值就删除
#how为all时,表示所有值都缺失时才删除
quotesdf_nan.fillna(quotesdf_nan.mean(),inplace=True)
#用均值填充缺失值.均值指该列数据的均值.因为一列是一种属性.inplace为真,则直接更改了原始数组
print(quotesdf_nan)

#用缺失值的非空上下数据填充 可能前后数据是有一定关联的
quotesdf_nan=pd.read_csv('WanZhuanShuJu/5chapter/AXP_NaN.csv',index_col='Date')#把data设为这个dataframe的index
quotesdf_nan.fillna(method='bfill')#用缺失值下一行数据填充该缺失值
#help(quotesdf_nan.fillna)

#异常值处理 也称离群点或噪声
print("会显示每一列数据的个数,均值,标准差,最小值,位于四分之一,二分之一,四分之三位置的数据,最大值\n",quotesdf_nan.describe())
#可以从这些信息中看出数据是否有异常
quotesdf_nan.loc['2019/10/5']=[6,200,6,6,6]#随便加一行数据模拟给定一些异常值
#成交量volume这一属性对应的数值的数量级比其他大很多,统一在一张图上会影响观察,故不列入

quotesdf_nan.iloc[:,0:4]#选择想要的数据 选择前四列
print("画箱型图\n")
plt.grid(True)#显示网格
quotesdf_nan_data=quotesdf_nan.drop('Volume',axis=1)#删除不需要的数据
plt.boxplot(quotesdf_nan_data)#boxplot方法画箱型图
#plt.show()
#参考文档https://www.jb51.net/python/285469i5o.htm
#用dataframe的布尔索引筛选数据
quo_3c=abs(quotesdf_nan-quotesdf_nan.mean())>3*quotesdf_nan.std()
print("先确定每个元素有无满足谬加减3西格玛原则\n",quo_3c)
print("这个是用了dataframe的布尔索引\n",quotesdf_nan[quo_3c])
print("保留所有不包含全空异常值的数据行\n即删除全空异常值的数据行\n",quotesdf_nan[quo_3c].dropna(how='all'))



