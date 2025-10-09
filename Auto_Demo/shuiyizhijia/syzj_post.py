'''#https://blog.csdn.net/qq_34495095/article/details/124046211?utm_medium=distribute.pc_relevant.none-task-blog-2~default~baidujs_baidulandingword~default-0-124046211-blog-109458252.235^v43^pc_blog_bottom_relevance_base2&spm=1001.2101.3001.4242.1&utm_relevant_index=3
    #靠这篇文章解决点击不到图标问题 原来是Mac屏幕渲染分辨率的原因'''

import pyautogui
import time
import xlrd
import pyperclip,json


#传入图片,实现左键点击该图片的功能
def click_left(img):
    i=1
    while True:
        try:
            location=pyautogui.locateCenterOnScreen(img,grayscale=False,confidence=i)
            print (f"{img}精度为{i}刚刚好")
            break
        except pyautogui.ImageNotFoundException:
            if i>0.4:
                print(f"{img}精度{i}太高了")
                i=i-0.1
            else:
                i=1
                print('未找到正确图标点击,0.1秒后重试')
                continue
    loca=pyautogui.click(location.x*0.5,location.y*0.5,clicks=1,interval=0.2,duration=0.1,button="left")
    print('loca',location)
    #time.sleep(1)

#传入图片,实现右键点击该图片的功能
def click_right(img):
    i=1
    while True:
        try:
            location=pyautogui.locateCenterOnScreen(img,grayscale=False,confidence=i)
            print (f"{img}精度为{i}刚刚好")
            break
        except pyautogui.ImageNotFoundException:
            if i>0.4:
                print(f"{img}精度{i}太高了")
                i=i-0.1
            else:
                i=1
                print('未找到正确图标点击,0.1秒后重试')
                continue
    loca=pyautogui.click(location.x*0.5,location.y*0.5,clicks=1,interval=0.2,duration=0.1,button="right")
    print('loca',location)
    #time.sleep(1)

#传入图片和文本,实现点击图片 然后输入文本
def write_text(img,str):
    i=1
    while True:
        try:
            location=pyautogui.locateCenterOnScreen(img,grayscale=False,confidence=i)
            print (f"{img}精度为{i}刚刚好")
            break
        except pyautogui.ImageNotFoundException:
            print(f"{img}精度{i}太高了")
            i=i-0.1
    loca=pyautogui.click(location.x*0.5,location.y*0.5,clicks=1,interval=0.2,duration=0.4,button="left")
    print('loca',location)
    pyautogui.typewrite(str)
    pyautogui.press('space')
    #time.sleep(0.5)


#视频号写入文本 不太一样 有点麻烦,所以得重写下
def write_text_sph(img,str,lll):
    i=1
    while True:
        try:
            location=pyautogui.locateCenterOnScreen(img,grayscale=False,confidence=i)
            print (f"{img}精度为{i}刚刚好")
            break
        except pyautogui.ImageNotFoundException:
            print(f"{img}精度{i}太高了")
            i=i-0.1
    loca=pyautogui.click(location.x*0.5,location.y*0.5,clicks=1,interval=0.2,duration=0.4,button="left")
    print('loca',location)
    pyautogui.typewrite(str)
    time.sleep(1)
    click_left(f'Auto_Demo/shuiyizhijia/sph/{lll}.png')
    #pyautogui.press('enter')

#小红书发布
def post_xhs():
    imgs=imgs={1:"google.png",
      2:"biaoqianye.png",
      3:"shuiyi.png",
      4:"发布.png",
      5:"shangchuang.png",
      6:"xiazai.png",
      7:"xiaoyu.png",
      8:"niko.png",
      9:"dakai.png",
      10:"fengmian.png",
      11:"shangchuangfengmian.png",
      12:"shangchuangtupian.png",
      13:"xiazai.png",
      14:"xiaoyu.png",
      15:"tupian.png",
      16:"dakai.png",
      17:"queding.png",
      "biaoti":"biaoti.png",
      "miaosu":"miaosu.png",
      "fabu":"fabu.png"}
    #先保证浏览器是关闭的
    click_right('Auto_Demo/shuiyizhijia/xhs/'+imgs[1])
    click_left('Auto_Demo/shuiyizhijia/xhs/tuichu.png')
    for i in range(17):
        if i==10 or i==8:
           print('鼠标停留5s...')
           time.sleep(5)#传视频和上传封面有时候需要一些时间,因此设置停留5s
        click_left('Auto_Demo/shuiyizhijia/xhs/'+imgs[i+1])

    #填写标题
    write_text('Auto_Demo/shuiyizhijia/xhs/'+imgs['biaoti'],'000')
    #填写内容
    write_text('Auto_Demo/shuiyizhijia/xhs/'+imgs['miaosu'],'111')
    #滚动页面
    pyautogui.scroll(-100)
    #发布
    click_left('Auto_Demo/shuiyizhijia/xhs/'+imgs['fabu'])
    print("小红书视频发布成功!")
    #不用再退出浏览器,因为下次每次都会自动识别退出
    # click_right('Auto_Demo/shuiyizhijia/xhs/'+imgs[1])
    # click_left('Auto_Demo/shuiyizhijia/xhs/tuichu.png')

#抖音发布
def post_dy():
    imgs={1:"google.png",
        2:"biaoqianye.png",
        3:"shuiyi.png",
        4:"shangchuang.png",
        5:"xiazai.png",
        6:"xiaoyu.png",
        7:"niko.png",
        8:"dakai.png",
        9:"fengmian.png",
        10:"shangchuangfengmian.png",
        11:"shangchuangtupian.png",
        12:"xiazai.png",
        13:"xiaoyu.png",
        14:"tupian.png",
        15:"dakai.png",
        16:"queding.png",
        "biaoti":"biaoti.png",
        "miaosu":"miaosu.png",
        "fabu":"fabu.png",
        "buyunxu":"buyunxu.png",}
    #先保证浏览器是关闭的
    click_right('Auto_Demo/shuiyizhijia/xhs/'+imgs[1])
    click_left('Auto_Demo/shuiyizhijia/xhs/tuichu.png')
    for i in range(16):
        if i==7 or i==15:
           print('鼠标停留5s...')
           time.sleep(5)#传视频和上传封面有时候需要一些时间,因此设置停留5s
        click_left('Auto_Demo/shuiyizhijia/dy/'+imgs[i+1])
    time.sleep(5)
    #填写标题
    write_text('Auto_Demo/shuiyizhijia/dy/'+imgs['biaoti'],'000')
    #填写内容
    write_text('Auto_Demo/shuiyizhijia/dy/'+imgs['miaosu'],'222')
    #滚动页面
    pyautogui.scroll(-100)
    #不允许他人下载视频
    click_left('Auto_Demo/shuiyizhijia/dy/'+imgs['buyunxu'])
    #发布
    click_left('Auto_Demo/shuiyizhijia/dy/'+imgs['fabu'])
    print("抖音发布成功!")
    #不用再退出浏览器,因为下次每次都会自动识别退出
    # click_right('Auto_Demo/shuiyizhijia/xhs/'+imgs[1])
    # click_left('Auto_Demo/shuiyizhijia/xhs/tuichu.png')


#视频号发布 视频号总是要重新登录
def post_sph():
    imgs={1:"google.png",
        2:"biaoqianye.png",
        3:"shuiyi.png",
        4:"fabiao.png",
        5:"shangchuang.png",
        6:"xiazai.png",
        7:"xiaoyu.png",
        8:"niko.png",
        9:"dakai.png",
        10:"fengmian.png",
        11:"shangchuangfengmian.png",
        12:"tupian.png",
        13:"dakai.png",#需要下拉
        14:"queding.png",
        #15:"queren.png",
        "biaoti":"biaoti.png",
        "duanbiaoti":"duanbiaoti.png",
        "fabu":"fabu.png",
        "huati":"huati.png"}

    #先保证浏览器是关闭的
    click_right('Auto_Demo/shuiyizhijia/xhs/'+imgs[1])
    click_left('Auto_Demo/shuiyizhijia/xhs/tuichu.png')
    for i in range(14):
        if i==9 or i==13:
            print('刚上传完视频加载封面需要点时间,鼠标停留5s...')
            time.sleep(7)
        if i==13:
            print('滚动鼠标,下拉页面中...')
            pyautogui.scroll(-100)
        click_left('Auto_Demo/shuiyizhijia/sph/'+imgs[i+1])
    time.sleep(5)
    print('传视频有时候需要一些时间,因此设置停留5s\n准备写入标题...')
    #填写标题
    write_text_sph('Auto_Demo/shuiyizhijia/sph/'+imgs['biaoti'],'333','shipinmiaosu')
    #增加话题 好像又是不太行
    #write_text_sph('Auto_Demo/shuiyizhijia/sph/'+imgs['huati'],'111','shipinmiaosu')
    #滚动页面
    pyautogui.scroll(-100)
    #发布
    click_left('Auto_Demo/shuiyizhijia/sph/'+imgs['fabu'])
    # click_right('Au1
    # Demo/shuiyizhijia/xhs/tuichu.png')
    print("视频号发布成功!")

if __name__ == '__main__':
    key=input('输入标题数字,选择要实现的功能?\n1.发布小红书\n2.发布抖音\n3.发布视频号\n4.发布小红书和抖音\n5.三个平台都发布\n')
    if key=='1':
        post_xhs()
    if key=='2':
        post_dy()
    if key=='3':
        post_sph()
    if key=='4':
        post_xhs()
        post_dy()
    if key=='5':
        post_dy()
        post_sph()
        post_xhs()

    



   

