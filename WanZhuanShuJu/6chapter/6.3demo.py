#简单的三角函数计算
#一组数据的快速傅里叶变换
# import scipy as sp
# import matplotlib.pyplot as plt
# from scipy import fftpack
# listA=sp.ones(500)
# listA[100:300]=-1
# f=fftpack.fft(listA)
# plt.plot(f)
# plt.show()

#图像处理库 pillow(pil) opencv skimage
from PIL import Image
im1=Image.open('wordcloud.jpg')
print(im1.size,im1.format,im1.mode)
size=(im1.width//2,im1.height//2)
im1.thumbnail(size)#创建缩略图
im1.save('wordcloud_small.jpg')
im2=open('wordcloud_small.jpg')
# out=im2.rotate(45)
# im1.paste(im2,(50,50))最后两行运行出错