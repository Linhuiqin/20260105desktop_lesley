#ndarray-n dimension arrary即n维数组
#纬度dimension称为轴(axis),轴的个数称为秩(rank) 
#axis=0指对每一列进行操作,axis=1就是对每一行进行操作 二维数组rank=2
#ndarray.ndim(秩)
# ndarray.shape(维度)
# ndarray.size(元素总个数)
# ndarray.dtype(元素类型)
# ndarray.itemsize(元素字节大小) 注:这些方法后面都没有括号

#创建数组的8种方法
import numpy as np
aArray=np.array([1,2,3])#初始化一个ndarray对象,创建一维数组
#print(aArray)
aArray2=np.array([(1,2,3),(4,5,6)])#初始化一个ndarray对象,创建二维数组
#print(aArray2)
aArray3=np.arange(1,5,0.5)#跟range很像,但它可以处理浮点数
aArray4=np.random.random((2,2))#随机数
aArray5=np.linspace(1,2,10,endpoint=False)#endpoint默认是为真
#在1-2之间创建一个个数为10的等差数列,终止点2不包含在内
aArray6=np.ones([2,3])
aArray7=np.zeros((2,2))
aArray8=np.fromfunction(lambda i,j:(i+1)*(j+1),(9,9))#生成一个9乘9的乘法口诀表
print('aArray',aArray,'\n','aArray2',aArray2,'\n','aArray3',aArray3,'\n',
      'aArray4',aArray4,'\n','aArray5',aArray5,'\n','aArray6',aArray6,'\n',
      'aArray7',aArray7,'\n','aArray8',aArray8)

'''数组切片'''
print("选择数组的第0行和第1行\n",aArray8[0:2])
print("选择数组的第0列和第2列\n",aArray8[:,[0,2]])#第一个参数写 : 表示每一行都要
print("选择数组的第0行和第2行\n",aArray8[1,[0,2]])
print("选择数组的奇数行\n",aArray8[::2])
'''aArray8[::a]指的是选择aArray8这个n维数组中的有规律的几行,行数特点是以a为公差的等差数列'''
print("选择数组的奇数列\n",aArray8[:,::2])
print("行数倒序排列,即最后一行变为第一行\n",aArray8[::-1])
print("列数倒序排列\n",aArray8[:,::-1])

#通过函数对n维数组进行操作
#reshape函数更改n维数组的维度
aArray8=np.fromfunction(lambda i,j:(i+1)*(j+1),(9,9))#生成一个9乘9的乘法口诀表
print(aArray8.shape)#查询数组的维度
bArray8=aArray8.reshape(3,27)
print("把9*9维度的数组改成3*27维度\n",bArray8)
#reshape应用-新建一个任意维度比如4*4的从1-16的这样一个数组
x=np.arange(1,17).reshape(4,4)
print("把数组转换成2行n列\n",x.reshape(2,-1))
print("机器学习中常常用此来改变数组形状,便于某些向量计算\n",x.reshape(-1,1))

'''遍历数组'''
for a in aArray2:
    print("遍历数组\n",a)

#vstack方法垂直方向拼接;hstack方法水平方向拼接,resize函数也可以更改数组维度
x.resize(2,8)#resize会改变数组维度并赋值给原数组,reshape并不改变原数组,除非你自己再去赋值给原数组
print("resize函数改变数组维度\n",x)
cArray=np.array([1,3,7])
dArray=np.array([3,5,8])
eArray=np.array([1,3,5,6,7])
fArray=np.arange(1,13).reshape(3,4)
gArray=np.arange(1,7).reshape(3,2)
print("把列数相同数组垂直方向拼接\n",np.vstack((cArray,dArray)))
print("把行数相同数组水平方向拼接\n",np.hstack((cArray,dArray,eArray)))
print("把行数相同数组水平方向拼接\n",np.hstack((fArray,gArray)))

#n维数组的运算,可以相加,可以相乘
'''数组形状不同时如何运算
此时会触发广播机制.默认逐个对比两个数组的维度,必须其中一个维度的长度为1的时候,可以运算.
且运算规则是默认把一维的这个复制扩充为相同维度
白话讲就是平行加行数必须相同,垂直加列数必须相同.'''
hArray=np.arange(1,4).reshape(3,1)
print("两数组相加\n",fArray,'\n',hArray,'\n',fArray+hArray)
print("两数组相乘\n",fArray,'\n',hArray,'\n',fArray*hArray)
print("数组和标量值(数字)2相加\n",fArray,'\n',fArray+2)#2会默认被扩充为同形状数组进行运算
'''用函数进行统计运算'''
print(aArray2,'\n',"sum函数求和\n",aArray2.sum())
print("按列求和\n",aArray2.sum(axis=0))
print("按行求和\n",aArray2.sum(axis=1))
print("返回最小值\n",aArray2.min())
print("返回最大值的索引index\n",aArray2.argmax())
print("平均值\n",aArray2.mean())
print("方差\n",aArray2.var())
print("标准差\n",aArray2.std())

#n维数组在线性代数中的专门应用
'''dot矩阵内积,linalg.det行列式,linalg.inv逆矩阵,linalg.solve多元一次方程组求根,
linalg.eig求特征值和特征向量'''
iArray=np.array([[1,2],[3,4]])
print("求行列式\n",np.linalg.det(iArray))
print("求逆矩阵\n",np.linalg.inv(iArray))
print("求矩阵内积\n",np.dot(iArray,iArray))

#n维数组的ufunc函数,即通用函数
'''它可以对数组的每个元素进行操作.这个函数很多都是在c语言级别实现的,
计算速度非常快.数据量大的时候,比math算的快
reduce,accumulate,add,all,any,arange,apply_along_axis,argmax,argmin,
argsort,average,bincourt,ceil,clip,conj,corrcoef,cov,cross,cumprod,
cumsum,diff,dot,exp,floor'''

#4.6节 变长字典series
'''字典是一种无序的数据结构,它的键和值存在映射关系,相互之间不独立.
series是一个定长有序的字典.由数据和索引组成,它的索引和值之间是独立的'''
import pandas as pd
#变长字典的创建
aSer=pd.Series([1,2.0,'a'])
print("输出的结果自带索引\n",aSer)
bSer=pd.Series(['apple','peach','lemon'],index=[1,2,3])
print("也可以自定义索引\n",bSer,"\n获取该字典的索引\n",bSer.index,"\n获取该字典的值\n",bSer.values)
print("可通过index来访问数据\n",bSer[1])
print("可以运算比如\n",aSer*2,"\n计算自然对数的n次方\n",np.exp(pd.Series([1,5,7])))

#Series的数据对其功能
'''NaN-not a number表示未定义或不可表示的值 可以理解为值是缺失的'''
data={'AXP':'86.40','CSCO':'122.64','BA':'99.44'}
sindex=['AXP','BA','CSCO','AAPL']
cSer=pd.Series(data,index=sindex)
print("Series的数据对齐功能\n",cSer)
print("判断字典中哪些值为空\n",pd.isnull(cSer))
dSer={'AXP':'86.41','CSCO':'122.65','CVX':'23.79'}#这个是字典
eSer=pd.Series(dSer)#生成为一个变长字典
print("两个变长字典相加,index索引没有匹配到的都为空\n",cSer+eSer)
'''因为以上例子中变长字典中的值都为字符串,因此相加是把两个字符串相加起来,而不是两个值相加
    如果是想要数值相加的结果,只需要值的部分都把引号去掉即可'''
print('======',pd.Series({}))