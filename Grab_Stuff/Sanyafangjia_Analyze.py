#先简单分析下我想知道的
import pandas as pd
import numpy as np

sanyas_data=pd.read_csv('Myown_Stuff/Sanyafangjia.csv',delimiter=',')
sanya_data=sanyas_data.iloc[:,[0,2]]
print('````````````',sanya_data.shape,'\n',sanya_data.sample(3))

#根据不同区对房价计算均值方差这一类的
