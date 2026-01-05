#批量修改指定文件夹的所有word文件名称
#太好用了,可以批量修改文件夹名称,也可以批量修改文件名称
#我有一个疑问,为什么有时候不能主动显示对应方法


import os,sys
#获取文件路径
path="/Users/linzhiying/Downloads/家教/高中课件/高一下/必修2/9统计/"
path="/Users/linzhiying/Downloads/家教/第一学期2/第一学期课件/8八上课件/15分式方程"
#定义函数
def rename(path):
    #对目录下的文件进行遍历
    for file in os.listdir(path):
        #判断是否是文件(查找以专题开口以docx结尾的文件)
        #if(file.startswith("数学") and file.endswith("考试")):
        if(file.endswith(".docx")) or(file.endswith(".pptx")) or(file.endswith(".zip")):
            newname=file.replace("-【上好课】八年级数学上册同步高效课堂（人教版）","")
            #把‘数学人教版2024七年级上册’替换掉
            #重命名
            os.rename(os.path.join(path,file),os.path.join(path,newname))

rename(path)
