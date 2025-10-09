#画折线图
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
# plt.plot([3,4,7,6,2,8,9],'g--')#横坐标没写默认就是0,1,2,3,'g--'指线条格式
# plt.show()
# #plt.savefig('保存路径')#可直接保存下来

# #用numpy数组绘制多组数据的折线图
# t=np.arange(0.,4.,0.1)
# plt.plot(t,t,t,t+2,t,t**2,'rD')#指的是有三组数据,(t,t),(t,t+2),(t,t**2)
# plt.show()


# plt.scatter(range(7),[3,4,7,6,2,8,9])#scatter散点图
# plt.show()
# plt.bar(range(7),[3,4,7,6,2,8,9])#柱形图
# plt.show()

# '''matplotlib属性-文字和字体属性,坐标轴和网格属性,子图(axes),子区(subplots),
#     色彩和样式,线宽,每英寸点数,图像大小'''
# plt.figure(figsize=(8,6),dpi=100)#图的大小8*6,精度100
# t=np.arange(0.,4.,0.1)
# plt.plot(t,t,color='red',linestyle='-',linewidth=3,label='Line 1')
# #颜色red,线形-,线宽3
# plt.plot(t,t+2,color='green',linestyle='',marker='*',linewidth=3,label='Line 2')
# plt.plot(t,t**2,color='blue',linestyle='',marker='+',linewidth=3,label='Line 3')
# plt.legend(loc='upper left')#把图例放左上方 如果填best指寻找最佳图例位置
# plt.title('Plot Example')
# plt.xlabel('X label')
# plt.ylabel('Y label')
# plt.show()

# '''subplot绘制子图'''
# plt.subplot(211)#行数、列数、要画的这个图所在区域编号 默认参数为111
# i=np.linspace(-np.pi,np.pi,300)#均匀产生区间内的一组数据
# plt.figure(1)
# plt.subplot(211)#第一个子图
# plt.plot(i,np.sin(i),color='r')
# plt.subplot(212)#第二个子图
# plt.plot(i,np.cos(i),color='g')
# plt.show()

# '''subplots绘制子图'''
# k=np.linspace(-np.pi,np.pi,300)#均匀产生区间内的一组数据
# fig,(ax0,ax1)=plt.subplots(2,1)
# #指定子图是两行一列的 函数第一个返回值是图对象本身 第二个返回的是各子图
# ax0.plot(i,np.sin(i),color='r')
# ax0.set_title('subplot1')
# plt.subplots_adjust(hspace=0.5)#设置两子图垂直方向的距离 水平方向为wspace
# ax1.plot(i,np.cos(i),color='g')
# ax1.set_title('subplot2')
# plt.show()

# '''另一种子图形式 axes()'''
# plt.axes([.1,.1,0.8,0.8])#数字代表离各个边界的距离
# plt.plot(i,np.sin(i),color='r')
# plt.axes([.3,.15,0.4,0.3])
# plt.plot(i,np.cos(i),color='g')
# plt.show()

''' pandas绘图'''
quotesdf=pd.read_csv('WanZhuanShuJu/spicy_demo/djidf&quotesdf/quotesdf.csv')
djidf=pd.read_csv('WanZhuanShuJu/spicy_demo/djidf&quotesdf/djidf.csv')
quotesdf.loc[:9,'close'].plot()#选择前10条记录中的收盘价close
plt.show()
quotesdf.loc[:9,['close','open']].plot()#画两条折线图
#直接把dataframe的index作为x轴数据,values作为y轴数据 因此比matplotlib相对方便些
plt.show()
#series中的plot方法,dataframe对象的loc方法是基于数据的标签来选择数据区域
#iloc方法是基于数据的位置来选择数据区域的
#[]:9,'close']指行标签0-9,包括9,列标签是close
ax=djidf.plot(kind='bar',x='code',y='price',color='g')
#x轴是股票代码code,y轴是最近一次成交价price,pie表示饼图
ax.set(ylabel='Price',xlabel='Stock Statistics of DJI')
#也可用set方法设置标题
plt.show()

'''matlplotlib的绘图库seaborn,它能更便捷地绘制出各种高颜值功能丰富的图'''