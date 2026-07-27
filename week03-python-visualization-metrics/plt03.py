import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']  # 微软雅黑
plt.rcParams['axes.unicode_minus'] = False             # 正确显示负号
import numpy as np

x = np.linspace(-3, 3, 50)
y = 2*x + 1

plt.figure(num=1, figsize=(8, 5),)
plt.plot(x, y,)

ax = plt.gca()
ax.spines['right'].set_color('none')
ax.spines['top'].set_color('none')
ax.spines['bottom'].set_position(('data', 0))
ax.xaxis.set_ticks_position('bottom')
ax.spines['left'].set_position(('data', 0))
ax.yaxis.set_ticks_position('left')

x0=1
y0=2*x0+1
plt.scatter(x0, y0, c='red')
plt.plot([x0,x0],[0,y0],'k--',linewidth=2.5)




# method 1
####################

plt.annotate(
    r'$2x+1=%s$' % y0,
    xy=(x0, y0),
    xycoords='data',
    xytext=(+30, -30),
    textcoords='offset points',
    fontsize=16,
    arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=.2')
)


# method 2
####################

plt.text(
    -3.7, 3,
    r'$This\ is\ the\ some\ text.\ \mu\ \sigma_i\ \alpha_t$',
    fontdict={'size': 16, 'color': 'r'}
)

plt.show()





# # 左上角
# ax.text(0.02, 0.98, '左上角', transform=ax.transAxes,
#         ha='left', va='top')
#
# # 右上角
# ax.text(0.98, 0.98, '右上角', transform=ax.transAxes,
#         ha='right', va='top')
#
# # 左下角
# ax.text(0.02, 0.02, '左下角', transform=ax.transAxes,
#         ha='left', va='bottom')
#
# # 右下角
# ax.text(0.98, 0.02, '右下角', transform=ax.transAxes,
#         ha='right', va='bottom')


x1 = [0, 1, 2, 3]
y1= [1, 3, 2, 4]

plt.plot(x1, y1, marker='o')

# 数据坐标位置
plt.text(1, 3, '点 A', color='red', ha='center', va='bottom')

# 相对于数据点偏移
plt.annotate(
    '最高点',
    xy=(3, 4),
    xytext=(10, 10),
    textcoords='offset points',
    color='blue'
)

# 固定在坐标轴右上角
ax1 = plt.gca()
ax1.text(
    0.98, 0.98,
    '示例图',
    transform=ax.transAxes,
    ha='right',
    va='top',
    fontsize=14
)

plt.show()