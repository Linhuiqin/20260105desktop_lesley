'''series对应的是一维序列,data frame对应的是二维表结构,是表格型的数据结构
    是有序数列,可以看成共享一个index的series集合
'''
#dataframe对象可以由列表,元祖,字典创建,也可以ndarray或series、文件创建,

import pandas as pd
import numpy as np
data={'name':['Wangdachui','Linling','Niuyun'],'pay':[4000,5000,6000]}
frame=pd.DataFrame(data)#用字典创建dataframe对象
print("name和pay为列索引columns,行索引没有定义的话就是默认index值\n",frame)


data2=np.array([('Wangdachui',4000),('Linling',5000),('Niuyun',6000)])
frame2=pd.DataFrame(data,index=range(1,4),columns=['name','pay'])
print("用array创建dataframe对象\n",frame2)
print("获取索引\n",frame2.index,"\n获取列索引\n",frame2.columns,"\n获取值\n",frame2.values)
frame.index=[3,4,5]
print("如何修改index的值\n",frame)
print("要选择第0列数据\n",frame['name'],"\n要选择第1列数据\n",frame.pay)
print("如何选择某一个区域 2表示行 1表示列\n",frame.iloc[:2,1])
frame['name']='admin'
print("修改某些元素的值\n",frame)
del frame['pay']
print("删除某些元素\n",frame)


#dataframe强大的统计功能,主要体现在有大量函数可以用
print("找最低工资\n",frame2.pay.min())#这个方法会默认把数值或者其它都转为字符串
print("找出高工资人群信息,假设大于等于5000即为高工资人群\n",frame2[frame2.pay>=5000])

'''小结:panda在设计的时候就考虑了一次性处理一个或者多个行或列,这种特殊实现方式称为
    矢量化.因此执行速度也会比for循环快,用panda时要优先考虑用矢量化方式处理数据,而不是
    用for循环'''