#时间序列分析项目实践 
#如果你是mooc网的数据分析师,现在有同学每天学习的行为日志数据,你的老板希望你从中
#对用户的行为习惯做一个分析,构建用户画像,你拿到这份数据之后
#有点难懂 没学点基础知识确实看不懂

import pandas as pd


list_data=[]
with open("WanZhuanShuJu/user_log.txt","r",encoding='utf-8') as file:
    lines=file.readlines()
    # for line in lines:
    #      list_data.append(line)
    file.close()  
    #print(list_data)

df=str(lines).split('\n') 
print(type(df),df)

columns=df[0].split(',')#每一行根据逗号分隔开