#利用免费财经数据接口tushare获取和分析数据 源自于慕课大学中《用python玩转数据》这一课程

# import tushare as ts
# ts.get_hist_data('600848',start='2020-03-01',end='2020-03-08')
#本接口即将停止更新，请尽快使用Pro版接口：https://tushare.pro/document/2
#解决办法--需要使用Pro版接口需要注册并登录获取token码：
#1、注册地址可使用这个链接 https://tushare.pro/register?reg=485192
#2、token获取方法：注册好后登陆账号，点击右上角 头像----个人主页----点击接口TOKEN----复制好了token
#3、设置token方法输入两行代码即可：
# token=' ' #' '里面输入你刚才得到的token
# pro=ts.pro_api(token) #初始化pro接口
# 运行
#pro版的tushare没有get_stock_basics()函数
#https://code84.com/345581.html源码巴士这个网站也不错

import tushare as ts

my_token='69262317b4e8bd394d0c7f98ef258c81a6acbf41f7eb31ce9ea72907'
pro=ts.pro_api(my_token)
#ts_600848=ts.get_hist_data('600848',start='2020-03-01',end='2020-03-08')
ts_600848=pro.daily(ts_code='000001.SZ',start_date='20201101',end_code='20201201')
print(ts_600848)