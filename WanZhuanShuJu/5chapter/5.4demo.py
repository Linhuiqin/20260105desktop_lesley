'''数据预处理之数据变换
    '''


# #波士顿房价数据集
# from sklearn import datasets
# boston=datasets.load_boston()
# print(boston.feature_names)因为涉及种族问题 这个数据被移除了 以下是可用的替换代码
import pandas as pd
import numpy as np

data_url = "http://lib.stat.cmu.edu/datasets/boston"
raw_df = pd.read_csv(data_url, sep="\s+", skiprows=22, header=None)
# 跳过了文件的前22行，没有使用文件的第一行作为列名
data = np.hstack([raw_df.values[::2, :], raw_df.values[1::2, :2]])
target = raw_df.values[1::2, 2]
# data包含了特征数据，而target包含了目标数据
# 因为原数据集是从23行开始，每两行对应一行的数据
# 所以data选择raw_df中的奇数行（raw_df.values[::2, :]）和偶数行的前两列（raw_df.values[1::2, :2]）
# target由raw_df 中的偶数行的第三列（raw_df.values[1::2, 2]）组成
print("这是Boston房价数据\n",data)
print("一共有",data.shape[0],"行数据",data.shape[1],"列数据")
print("目标属性medv即房价中位数具体值为\n",target)
#选择NOX,RM,AGE这三个特征做规范化处理 分别为一氧化氮浓度,平均每居民房数
#1940年前建成的所有者占用单位的比例
df=pd.DataFrame(data[:,4:7])
#因为不知道怎么找到属性名称
names = ["CRIM", "ZN", "INDUS", "CHAS", "NOX", "RM", "AGE", "DIS", "RAD", "TAX", "PTRATIO", "B", "LSTAT", "MEDV"]
df.columns=names[4:7]#给它加上columns的值 到这一步就是构建好dataframe了
print(df.info())

'''最小-最大规范化数据
    x=(x-min)/(max-min)
    这样处理后数据值都落在了(0,1)区间
    适合不涉及距离度量的场景'''
#手工写代码规范数据
print("这最大最小是数据规范化的结果,把数据统一在0-1之间\n",(df-df.min())/(df.max()-df.min()))
#调用函数来规范化数据
from sklearn import preprocessing
print("跟上面手工写代码是一样结果\n",preprocessing.minmax_scale(df))

'''z-score规范化数据
    x=(x-x平均数)/标准差 这种方法使用最多
    处理后数据均值为0,标准差为1
    '''
print("这是z-score数据规范化的结果\n",(df-df.mean())/df.std())
print("这是调用函数z-score数据规范化的结果\n",preprocessing.scale(df))

'''小数定标规范化数据
    x=x/(10^j),j为要移动的小数点位数
    让数据落在-1,1之间
    移动小数点位置,移动位数
    取决于属性绝对值的最大值
    ceil()指的是向上取整.比如1.95,取的就是2
    pow(x,y)就是x的y次方'''
j=np.ceil(np.log10(df.abs().max()))
print("小数定标规范化数据\n",df/pow(10,j))

'''连续属性离散化
    分箱法 可平滑噪声 可用来做连续属性的离散化'''

#处理波士顿房价中的AGE属性
print("等宽法结果\n",pd.cut(df.AGE,5,labels=range(5)))
#给定0-4这五个标签,每个标签中的个数不一定相同,bins值为5

#设定bins值,更细粒度范围确定
bins=[1,2,3,4,5]#指的是设定了这样的等宽长度(1,2](2,3](3,4](4,5)
print("等频法结果2\n",pd.qcut(df.AGE,5,labels=range(5)))
#给定的0-4这五个标签中的个数会是相同

'''数据特征二值化'''
from sklearn.preprocessing import Binarizer
print("把target的(1,306)维度shape成(306,1)\n",target.reshape(-1,1))
#target中的数据对应的是房价中位数
print("数据二值化结果\n",Binarizer(threshold=20.0).fit_transform(target.reshape(-1,1)))
#设定的阈值为20,也就是大于20值为1,小于20值为0,,可以作为高价房和非高价房的应用