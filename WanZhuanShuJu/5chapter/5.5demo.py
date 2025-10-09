'''数据预处理之数据规约
    及降维处理或者抽样处理 因为现实数据可能会非常多
    '''
# #波士顿房价数据集
# from sklearn import datasets
# boston=datasets.load_boston()
# print(boston.feature_names)因为涉及种族问题 这个数据被移除了 以下是可用的替换代码
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data_url = "http://lib.stat.cmu.edu/datasets/boston"
raw_df = pd.read_csv(data_url, sep="\s+", skiprows=22, header=None)
# 跳过了文件的前22行，没有使用文件的第一行作为列名
data = np.hstack([raw_df.values[::2, :], raw_df.values[1::2, :2]])
target = raw_df.values[1::2, 2]
# data包含了特征数据，而target包含了目标数据
# 因为原数据集是从23行开始，每两行对应一行的数据
# 所以data选择raw_df中的奇数行（raw_df.values[::2, :]）和偶数行的前两列（raw_df.values[1::2, :2]）
# target由raw_df 中的偶数行的第三列（raw_df.values[1::2, 2]）组成


'''属性规约PCA'''
from sklearn.decomposition import PCA
from sklearn import preprocessing
x=preprocessing.scale(data)
#先将不包含目标属性的数据做标准化处理
#z-score规范化数据,x=(x-x平均数)/标准差 这种方法使用最多,处理后数据均值为0,标准差为1
pca=PCA(n_components=5)
#n_components=算法中要保留的主成分个数,即特征数.默认值none保留所有特征
#2表示保留2个特征,'mle'表示会自动选择满足所求法方差百分比的特征个数
pca.fit(x)
#用数据x训练pca模型
print("返回各个成分各自的方差百分比即变量的方差贡献率\n方差百分比越大向量权重越大",pca.explained_variance_ratio_)
print("把上面的结果相加\n",sum([0.47129606,0.11025193,0.0955859,0.06596732,0.06421661]),"\n说明前5个成分解释了数据中80.73%的变化")

'''数值规约-直方图'''
data_2=np.random.randint(1,10,50)#生成50个随机整数
print(data_2)
plt.hist(data_2)#画直方图
# plt.show()#横坐标为值,纵坐标为这个值出现的频数
bins=np.linspace(data_2.min(),data_2.max(),3,endpoint=True)
#从最小值开始到最大值,endpoint=true指包含终止值
print("\n",bins)
#基于这三个点,把区间分成2个,一个是[1,5),一个是[5,9]
plt.hist(data_2,bins=bins,rwidth=0.95,edgecolor='k')
# plt.show()#数据被分到2个箱子中,

'''数值规约-抽样'''
#随机抽样
from sklearn import datasets
iris=datasets.load_iris()
iris_df=pd.DataFrame(iris.data)
iris_df.columns=iris.feature_names
print("不放回抽样10次\n",iris_df.sample(n=10))
print("抽取30%的数据,一共是45条\n",iris_df.sample(frac=0.3))
print("有放回抽样10次\n",iris_df.sample(n=10,replace=True))

#分层抽样 在target=0的子集中抽30%共15条记录
iris_df['target']=iris.target#先把目标属性加入iris_df中
print("选出iris_df.target=0的50条记录\n",iris_df[iris_df.target==0])
A=iris_df[iris_df.target==0]
print("抽取出目标数据\n",iris_df[iris_df.target==0].sample(frac=0.3))
B=iris_df[iris_df.target==0].sample(frac=0.3)
print("把两组数据结果合在一块\n",A.append(B))