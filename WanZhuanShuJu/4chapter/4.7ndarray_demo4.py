#生成符合要求的学号

import random

def func(data):
    cls_no=random.choice(list(data.keys()))
    #基于data字典的键,用choise函数生成随机数 choise指的是在其中随机选取
    stu_no=random.randint(1,data[cls_no])
    #基于班级号获得人数,学号范围就是从1到该人数
    print(cls_no,stu_no)
    return '{}{:02}'.format(cls_no,stu_no)#这个叫格式化字符串

if __name__=="__main__":
    data={'A001':32,'A002':47,'A003':39,'A004':42}
    result=set()#创建一个空集合
    while len(result)<10:
        result.add(func(data))
    #在学号个数没有满的情况下,把学号不断加入这个集合当中
    #这个做法太巧了,因为集合不会有重复的元素
    print(result)
