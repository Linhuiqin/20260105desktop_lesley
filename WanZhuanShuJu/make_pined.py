import numpy as np
import matplotlib.pyplot as plt
N = 100 # number of points per class
D = 2 # dimensionality
K = 3 # number of classes

X = np.zeros((N*K,D)) # data matrix (each row = single example)
# print(f'生成300*2大小的数组,值都是0\n{X}\n')
y = np.zeros(N*K, dtype='uint8') # class labels
print(f'生成300个数据,一维数组,值都是0\n{y}')
for j in range(K):
  ix = range(N*j,N*(j+1))
  r = np.linspace(0.0,1,N) # radius
  print(f'0-1之间取100个数\n{r}\n')
  t = np.linspace(j*4,(j+1)*4,N) + np.random.randn(N)*0.2 # theta
  print(f'这是啥不太清楚\n{t}\n{np.random.randn(N)*0.2}')
  X[ix] = np.c_[r*np.sin(t), r*np.cos(t)]
  y[ix] = j

print(f'\n{r}\n{X}\n{y}')
# # lets visualize the data
# plt.scatter(X[:, 0], X[:, 1], c=y, s=40, cmap=plt.cm.Spectral)
# plt.show()