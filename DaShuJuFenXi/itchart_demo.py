import itchat
import matplotlib.pyplot as plt
import os

itchat.login()
itchat.send('你好')
# itchat.auto_login(hotReload=-True)#避免每次都登陆
# itchat.dump_login_status()

# #获取微信好友信息
# friends=itchat.get_friends(update=True)[:]

# #获取好友性别占比,绘制饼图
# man=0
# woman=0
# other=0
# total=len(friends[1:])
# for finfo in friends[1:]:
#     sex=finfo['Sex']
#     if sex==1:
#         man+=1
#     elif sex==2:
#         woman+=1
#     else:
#         other+=1
# #绘制饼图
# man_ratio=int(man)/total*100
# woman_ratio=int(woman)/total*100
# other_ratio=int(other)/total*100
# plt.rcParams['font.sans-serif'] = ['SimHei']

# plt.rcParams['axes.unicode_minus'] =False

# plt.figure(figsize=(5, 5))

# sex_li = ['男', '女', '其他']

# radius = [0.01, 0.01, 0.01]

# colors = ['red', 'yellowgreen', 'lightskyblue']

# proportion = [man_ratio, woman_ratio, other_ratio]

# plt.pie(proportion, explode=radius, labels=sex_li, colors=colors, autopct='%.2f%%')# 绘制饼图

# # 加入图例 loc =  ‘upper right’ 位于右上角 bbox_to_anchor=[0.5, 0.5] # 外边距 上边 右边 borderaxespad = 0.3图例的内边距

# plt.legend(loc="upper right", fontsize=10, bbox_to_anchor=(1.1, 1.1), borderaxespad=0.3)

# plt.show()