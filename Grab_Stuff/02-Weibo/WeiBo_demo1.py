#为上面代码的进阶练习，爬取前十页评论的所有表情包
import requests
import json
import os
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
#from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
import time
'''
第一页评论地址https://m.weibo.cn/comments/hotflow?id=4333036507864049&mid=4333036507864049&max_id_type=0
       第二页https://m.weibo.cn/comments/hotflow?id=4333036507864049&mid=4333036507864049&max_id=174979505889554&max_id_type=0'''
url='https://m.weibo.cn/comments/hotflow?id=4333036507864049&mid=4333036507864049&max_id_type=0'
#login_url='https://passport.weibo.cn/sso/login'
#login_data={'username':'18850555804',#表单数据
#            'password':'linhuiqin199304'}


#session=requests.Session()#定义session类
#r=session.post(login_url,login_data)#这步只是为了获取表单数据
#r_cookie=session.cookies#获取登陆后的表单数据
#print('11111111111Cookies',r_cookie)
#r=session.get(url)
#print(r.text)



#获取下一页网页ID地址信息
def get_everypage_url():
    my_loginname='18850555804'
    my_password='linhuiqin199304'
    #用selenium
    browser=webdriver.Chrome()
    browser.get('https://passport.weibo.cn/signin/welcome?entry=mweibo&r=https%3A%2F%2Fm.weibo.cn%2Fcomments%2Fhotflow%3Fid%3D4333036507864049%26max_id%3D174979505889554')
    #browser.find_element_by_class_name('btn btnWhite').click()#通过class名字定位节点并点击
    browser.find_element(By.XPATH,'//div[@class="action"]/a[2]').click()
    #跳转网页到登陆页面
    time.sleep(2)
    browser.find_element(By.XPATH,'//p[@class="input-box"]/input').send_keys(my_loginname)
    browser.find_element(By.ID,'loginPassword').send_keys(my_password)#传入账号密码
    browser.find_element(By.ID,'loginAction').click()#点击登录 #输入账号密码并点击了登陆，跳转到获取短信验证码页面
    time.sleep(2)
    browser.find_element(By.XPATH,'//div[@class="my-btn-box"]/a').click()#这里是点击获取短信验证码
    #接下来要传入短信验证码
    time.sleep(10)
    yanzheng=input("输入六位验证码：")#把六位验证码赋值到yanzheng中
    time.sleep(2)
    browser.find_element(By.XPATH,'//span[@class="my-input fz16 fc-33 my-td-txt"]/input').send_keys(yanzheng)#成功把验证码输入到表格中
    time.sleep(15)
    browser.find_element(By.XPATH,'//div[@class="my-btn-box"]/a').click() #10.14我感觉是可以了。再验证下看能不能行的通
    

    url_sum=[]
    url1='https://m.weibo.cn/comments/hotflow?id=4333036507864049&mid=4333036507864049&max_id_type=0'
    url_sum.append(url1)
#    print(type(url_sum),url_sum)
#    print(url_sum[0],type(url_sum))
    #初始网页单独定义
    for i in range(5): 
        r_everypage=browser.get(str(url_sum[i]))   
        data_biaoqing=json.loads(r_everypage.text)
        next_url_id=data_biaoqing.get('data').get('max_id')
        url_next='https://m.weibo.cn/comments/hotflow?id=4333036507864049&max_id='+str(next_url_id)#+'&max_id_type=0'
        print(url_next,type(url_next))
        url_sum.append(url_next)
        print(url_sum,'第',i+1,'次循环')
#获取一页表情包图片地址，传入该页获取内容，
def onepage_faceget(data_biaoqing):
    root='Scrab_Stuff/WeiBo_Demo1/'#定义一个根目录
    for i in range(18):
        url_face=data_biaoqing.get('data').get('data')[i].get('pic').get('large').get('url')
       # print(url_face)这个是获取data_biaoqing内的图片地址
        path=root+url_face.split('/')[-1]#url.split('/')[-1]指URL反斜杠分隔的最后一段
        try:
            if not os.path.exists(root):#判断当前根目录存不存在，不存在就建立一个
                os.mkdir(root)
            if not os.path.exists(path):#判断这个文件是否存在
               r=requests.get(url_face)
               with open(path,'wb') as f:
                    f.write(r.content)
                    f.close()
                    print("文件保存成功")
            else:
                print("文件已存在")
        except:
            print("文件爬取失败")
            

if __name__=='__main__':
    get_everypage_url()
#待解决问题,点击完登录后需要填写验证码,所以需要会识别验证码 ,然后是获取短信验证码