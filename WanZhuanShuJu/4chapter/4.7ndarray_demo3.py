#要实现的功能是,按照班级统计人数并进行排序

def func(stu_list):
    d={}#这是一个字典
    for item in stu_list:
        r=item.split('_')
        a=r[0]
        b=r[1].strip()#去掉尾部换行符,a是班级编号 b是学生学号
        # print("a是",a,"\nb是",b)
        if a not in d:
            d[a]=[b]#数据以列表形式来保存
            # print("d是 没重复",d)
        else:
            d[a]+=[b]#键如果重复,就添加值进去
            # print("重复部分",d)
    lst=sorted(d.items(),key=lambda d: len(d[1]),reverse=True)
    '''sorted函数用于排序,指的是对d里面的键值对排序
    key=lambda d:(d[0])意思是基于键排序
    lambda后面的d指的是前面的d.items(),如果想要基于值排序,写成
    key=lambda d:(d[1])
    如果要先基于值排序,再基于键排序,写成key=lambda d:(d[1],d[0])
    如果要按值的个数,也就是长度排序,写成key=lambda d:len(d[1])
    reverse=True意思是逆序排列'''
    return lst

if __name__=="__main__":
    try:
        with open('WanZhuanShuJu/class_data.txt') as f:
            stu_list=f.readlines()
            print(type(stu_list))
    except FileNotFoundError:
        print('the file dose not exist')
    else:
        result=func(stu_list)
        for item in result:
            print(item[0],'->',item[1])