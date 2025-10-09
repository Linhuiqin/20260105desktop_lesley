#聚类分析 k-均值算法

#根据成绩寻找潜在的学霸 根据list6的成绩去找他的同类
import numpy as np
from scipy.cluster.vq import vq,kmeans,whiten
list1=[88.0,74.0,96.0,85.0]
list2=[92.0,99.0,95.0,94.0]
list3=[91.0,87.0,99.0,95.0]
list4=[78.0,99.0,97.0,81.0]
list5=[88.0,78.0,98.0,84.0]
list6=[100.0,95.0,100.0,92.0]
data=np.array([list1,list2,list3,list4,list5,list6])
whiten1=whiten(data)#算出各列元素的标准差
centroids,_=kmeans(data,2)#对数据进行聚类,2指的是聚成两类,学霸和非学霸
#返回的是一个元祖,我们只需要用到它的第一个值,即一个聚类中心数组,第二个_表示我们不需要
result,_=vq(whiten1,centroids)#矢量化函数,可以对每一个数据,即每一个人归类
print(result)
#为啥不行

#同样是上面例子,以下使用著名机器学习包scikit-learn来解决
#scikit是python一个开源机器学习模块,
from sklearn.cluster import KMeans
kmeans=KMeans(n_clusters=2).fit(data)#fit其实是一个学习过程,对前面kmeans聚两类进行学习
pred=kmeans.predict(data)#predict根据聚类结果确定数据所属类别
print(pred)
#这个结果是OK的

#基于10只道指成分股近一年来相邻两天的收盘价涨跌数据规律对他们进行聚类
#代码在截图里

