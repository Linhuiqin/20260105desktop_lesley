'''数据集下载地址
    http://files.grouplens.org/datasets/movielens/ml-100k.zip'''

import pandas as pd
import numpy as np

unames=['user_id','age','gender','occupation','zip code']#表头信息
users=pd.read_csv('WanZhuanShuJu/6chapter/ml-100k/u.user',sep='|',names=unames)
    #添加表头信息,根据|符号分割数据
rnames=['user_id','item_id','rating','timestamp']#表头信息
ratings=pd.read_csv('WanZhuanShuJu/6chapter/ml-100k/u.data',sep='\t',names=rnames)
    #数据筛选,根据缩进来分割数据
users_df=users.loc[:,['user_id','gender']]
ratings_df=ratings.loc[:,['user_id','rating']]
rating_df=pd.merge(users_df,ratings_df)
#print(rating_df)
    #获取到了想要的数据
print("根据gender属性对rating数据进行标准差计算\n",rating_df.groupby('gender').rating.std())
print("根据gender属性对rating数据进行标准差计算\n",rating_df.groupby('gender').rating.apply(pd.Series.std))
'''以上计算标准差用的是pandas的std()方法,它用的分母是n-1而不是n,这是一种更符合自然的无偏估计
    np.std()是默认有偏估计的,要设置特殊参数值才能无偏估计'''

'''先统计每个用户的综合评分均值,再算标准差'''
rating_average=rating_df.groupby(['user_id','gender']).apply(np.mean)
print(rating_average)
print(rating_average.groupby('gender').rating.std())

'''小结:主要是用groudpy方法解决问题
    pandas中的pivot_table()函数也可,就是透视表的意思
    下面就是用透视表来重复上面所实现的功能'''

second_way=pd.pivot_table(rating_average,values='rating',index='gender',aggfunc=pd.Series.std)
print("第二种方法获取想要的结果\n",second_way)

print("用透视表筛选数据\n",pd.pivot_table(rating_df,index=['user_id','gender'],values='rating'))
k=pd.pivot_table(rating_df,index=['user_id','gender'],values='rating')
print("获取结果当中女性数据\n",k.query("gender==['F']"))
l=k.query("gender==['F']")
print("获取女性数据标准差\n",pd.Series.std(l))