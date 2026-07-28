import matplotlib.pyplot as plt
import numpy as np


x = np.linspace(-3, 3, 50)
y = 0.1 * x

plt.figure()

plt.plot(x, y, linewidth=10,zorder=1)#zorder决定绘图顺序
plt.ylim(-2, 2)

ax = plt.gca()

# 隐藏右边框和上边框
ax.spines['right'].set_color('none')
ax.spines['top'].set_color('none')

# 将 x 轴刻度放到底部，并把 x 轴移动到 y=0 的位置
ax.xaxis.set_ticks_position('bottom')
ax.spines['bottom'].set_position(('data', 0))

# 将 y 轴刻度放到左边，并把 y 轴移动到 x=0 的位置
ax.yaxis.set_ticks_position('left')
ax.spines['left'].set_position(('data', 0))

for label in ax.get_xticklabels()+ax.get_yticklabels():
    label.set_fontsize(12)
    label.set_bbox(dict(facecolor='white', edgecolor='none',alpha=0.7))




plt.show()