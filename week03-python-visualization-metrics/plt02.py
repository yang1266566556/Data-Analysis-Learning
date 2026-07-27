import matplotlib.pyplot as plt
import numpy as np




x = np.linspace(-3, 3, 50)
y1 = 2*x + 1
y2 = x**2

# plt.figure()
# plt.plot(x, y1)

plt.figure(num=3, figsize=(8, 5))
l1=plt.plot(x, y2,label="up")
l2=plt.plot(x, y1, color='red', linewidth=1.0, linestyle='--', label="down")


plt.xlim(-1, 2)
plt.ylim(-2, 3)
plt.xlabel('x')
plt.ylabel('y')
plt.xticks(np.linspace(-1, 2, 5))
plt.yticks(
    [-2, -1.8, -1, 1.22, 3],
    [r'$really\ bad$', r'$bad\ \alpha$', r'$normal$', r'$good$', r'$very\ good$']
)
#gca ='get current axis'
ax=plt.gca()
ax.spines['right'].set_visible(False)#设置为不可见
ax.spines['top'].set_visible(False)
# 隐藏上、右边框
ax.spines['right'].set_color('none')#把颜色设为none
ax.spines['top'].set_color('none')


ax.xaxis.set_ticks_position('bottom')
ax.yaxis.set_ticks_position('left')
# 将下边框移动到 y=0 的位置
ax.spines['bottom'].set_position(('data', 0))#outword  往外偏移具体数值
# 将左边框移动到 x=0 的位置
ax.spines['left'].set_position(('data', 0))#axes 将坐标轴放在绘图区的比例位置


plt.legend(loc='best')
plt.show()