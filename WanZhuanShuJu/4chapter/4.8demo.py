'''如何创建一个边界值为1,内部为0的数组
先产生一个全1的二维数组,然后通过切片选择出内部区域后将值设为0'''

import numpy as np
x=np.ones([10,10])
x[1:-1,1:-1]=0
print('边界值为1,内部为0的数组\n',x)

'''设置全0或全1数组,除了np.ones(),np.zeros(),
还可以用np.full()函数,且它的扩展性更好'''
print("full函数生成全1数组\n",np.full((10,10),1))
print("full函数生成全pi数组\n",np.full((10,10),np.pi))
print("full_like,ones_like,zeros_like函数\n",np.full_like(x,5))
print("创建一个单位数组\n",np.identity(10),np.eye(8))
print("eye()函数功能更强大,k值影响对角线位置,k默认值为0\n",np.eye(8,k=1))

'''用random模块从正态分布和均匀分布中各采样若干个元素'''
print("正态分布 期望和标准差分别设为0,5,采样100个\n",np.random.normal(0,5,100))
print("均匀分布 两边界值分别用-5和5,采样100个\n",np.random.uniform(-5,5,100))

'''二维数组中有放回或无放回地采样出k行数据'''
A=np.random.rand(3,5)
mask=np.random.choice(np.arange(A.shape[0]),2,replace=True)
#从现有数据中随机选出两行数据,有放回  如果replace=false则为无放回
print("某一次采样的结果 因为是有放回 所以有可能取到重复数据\n",A,A[mask])


'''数组的布尔索引 在一个数组中如何获得满足条件的元素'''
B=np.arange(1,101)
print("获取其中小于等于50的元素\n",B[B<=50])#B<=50得到的是true或false这些布尔值
print("获取大于50的偶数\n",B[(B>50)&(B%2==0)])
B[B%2==0]=-1
print("把其中所有偶数变为-1\n",B)#这个方法修改的是原始数组,不太安全
C=np.arange(1,10)
print("数组C\n",C)
print("把其中所有偶数变为2\n",np.where(C%2==0,2,C))#第一个填条件,第二个条件为真时候获取元素值2,第三个否则就是原始数据)
#where函数不改变原始数据 满足条件执行2,不满足条件执行C

#计算每个同学每门课与该课程均值的差值 np数组支持矢量运算
#可以先算出每门课的均值,用原始成绩减去均值就可以了
scores=np.array([[98,76,87],[76,88,91]])
score_mean=scores.mean(axis=1,keepdims=True)#先按行求均值,保持新数组维度不变
print("求与均值的差值\n",scores-score_mean)
