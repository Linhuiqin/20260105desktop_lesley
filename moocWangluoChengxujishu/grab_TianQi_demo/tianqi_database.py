import sqlite3

#做几个关于这个文件的操作函数
con=None
cursor=None

#打开数据库的函数
def openDB():
    global con,cursor
    try:
        con=sqlite3.connect("tianqi_data.db")#新建一个名为tianqi_data的数据库
        cursor=con.cursor()
        try:
            cursor.execute("drop table tianqi")#新建并打开一个数据库后,我们希望能清空这个名为tianqi的数据库
        except:
            pass#如果打开后没有表就会自动pass跳过
        sql="""
        create table tianqi(
               cityname varchar(16),
               date varchar(16),
               wea varchar(32),
               hightem varchar(8),
               lowtem varchar(8)
               )"""
        cursor.execute(sql)#创建上面写好的这个表(上面写的是表格的元素格式之类的)
    except Exception as err:
        print(err)

#关闭数据库 
def closeDB():
    global con,cursor
    con.commit()
    con.close()
    
#插入数据
def insertDB(cityname,date,wea,hightem,lowtem):
    global con,cursor
    try:
       sql="insert into tianqi(cityname,date,wea,hightem,lowtem) values (?,?,?,?,?)"#问号指的是占位符
       cursor.execute(sql,[cityname,date,wea,hightem,lowtem])#这就是插入了一条信息
    except Exception as err:
        print(err)

#由于.db文件在这里显示不出来,所以可以写一个显示打印信息的函数
def showDB():
    global con,cursor
    #print("111111------------------------------------------------------------------")
    sql="select cityname,date,wea,hightem,lowtem from tianqi" 
    #print("222222------------------------------------------------------------------")
    cursor.execute(sql)
    #print("333333------------------------------------------------------------------")
    rows=cursor.fetchall()
    #print("444444------------------------------------------------------------------",type(rows))
    for row in rows:
        #print("55555------------------------------------------------------------------")
        print(row[0],row[1],row[2],row[3],row[4])
        #print("66666------------------------------------------------------------------")
    #奇怪,运行程序只打印出66666这一行----已解决了