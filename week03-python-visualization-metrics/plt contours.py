import matplotlib.pyplot as plt
import numpy as np


def f(x, y):
    # the height function
    return (1 - x / 2 + x**5 + y**3) * np.exp(-x**2 - y**2)


n = 256

x = np.linspace(-3, 3, n)
y = np.linspace(-3, 3, n)

# 生成网格点
X, Y = np.meshgrid(x, y)

# 计算每个网格点对应的高度值
Z = f(X, Y)

# use plt.contourf to filling contours
# X, Y and value for (X,Y) point
plt.contourf(X, Y, Z, 8, alpha=0.75, cmap=plt.cm.hot)#表示把高度分成 8 个层级,即密集程度

# use plt.contour to add contour lines
C = plt.contour(X, Y, Z, 8, colors='black', linewidths=0.5)

# adding label
plt.clabel(C, inline=True, fontsize=10)

plt.xticks(())
plt.yticks(())

plt.show()