import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# x=np.linspace(-3,3,100)
# y1=2*x+1
# y2=x**2
# plt.figure(figsize=(10,10))
# plt.plot(x,y1,color='r',label='y1')
# plt.xlabel('x')
# plt.ylabel('y1')
# plt.show()
# plt.figure(figsize=(10,10))
# plt.plot(x,y2,color='b',label='y2')
# plt.xlabel('x')
# plt.ylabel('y2')
# plt.show()

# x = np.linspace(0, 10, 20)
# y = x ** 2
#
# plt.figure(figsize=(8, 5))
#
# plt.plot(
#     x, y,
#     color='red',          # 红色线
#     linestyle='--',       # 虚线
#     linewidth=2,          # 线宽
#     marker='o',           # 圆形数据点
#     markersize=5,         # 点的大小
#     markerfacecolor='yellow',  # 点内部黄色
#     markeredgecolor='black',   # 点边框黑色
#     label='y = x²',       # 图例名称
#     alpha=0.8             # 略微透明
# )
#
# plt.xlabel('x')
# plt.ylabel('y')
# plt.legend()
# plt.grid(True)  # 显示网格
# plt.show()




x1 = np.linspace(-3, 3, 50)
y1 = 2*x1 + 1
y2 = x1**2

plt.figure()
plt.plot(x1, y1)

plt.figure(num=3, figsize=(8, 5))
plt.plot(x1, y2)
plt.plot(x1, y1, color='red', linewidth=2.0, linestyle='--')

plt.show()