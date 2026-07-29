import matplotlib.pyplot as plt
import numpy as np

x = np.arange(0, 10, 0.1)
y1 = 0.05 * x**2
y2 = -y1

fig, ax1 = plt.subplots(figsize=(8, 5))

# 创建共享 X 轴的右侧 Y 轴
ax2 = ax1.twinx()

# 绘制曲线
line1, = ax1.plot(x, y1, 'g-', label='y1 = 0.05x²')
line2, = ax2.plot(x, y2, 'b--', label='y2 = -y1')

# 设置坐标轴标签
ax1.set_xlabel('X data')
ax1.set_ylabel('Y1', color='green')
ax2.set_ylabel('Y2', color='blue')

# 设置两侧刻度文字的颜色
ax1.tick_params(axis='y', colors='green')
ax2.tick_params(axis='y', colors='blue')

# 添加标题
ax1.set_title('Double Y-axis Plot')

# 合并两个坐标轴中的图例
ax1.legend(
    handles=[line1, line2],
    loc='best'
)

plt.show()





y = np.arange(0, 10, 0.1)
x1 = y**2
x2 = np.sqrt(y)

fig, ax1 = plt.subplots()

# 创建共享 Y 轴的第二个 X 轴
ax2 = ax1.twiny()

ax1.plot(x1, y, 'g-', label='x1 = y²')
ax2.plot(x2, y, 'b--', label='x2 = √y')

ax1.set_xlabel('X1', color='green')
ax2.set_xlabel('X2', color='blue')
ax1.set_ylabel('Y')

ax1.tick_params(axis='x', colors='green')
ax2.tick_params(axis='x', colors='blue')

plt.show()
