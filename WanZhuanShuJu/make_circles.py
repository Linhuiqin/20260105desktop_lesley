#本节目标是 建立一个分类模型用于处理特定形状的数据,这里是以处理圆圈形状数据为例
from sklearn.datasets import make_circles
# Make 1000 samples
n_samples = 1000
# Create circles
X, y = make_circles(n_samples,
                    noise=0.03, # a little bit of noise to the dots
                    random_state=42) # keep random state so we get the same values
print(f"First 5 X features:\n{X[:5]}")
print(f"\nFirst 5 y labels:\n{y[:5]}")

#把数据画出来
# import matplotlib.pyplot as plt
# plt.scatter(x=X[:, 0],
#             y=X[:, 1],
#             c=y,
#             cmap=plt.cm.RdYlBu)
# plt.show()

#用dataframe创建圆圈形状的数据
import pandas as pd
circles = pd.DataFrame({"X1": X[:, 0],"X2": X[:, 1],"label": y})
print(f"\n获取前10行数据\n{circles.head(10)}")
print(f"\n获取标签{circles.value_counts}")