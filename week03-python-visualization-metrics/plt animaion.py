import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from celluloid import Camera
fig, ax = plt.subplots(figsize=(8, 4))

x = np.arange(0, 2 * np.pi, 0.01)

# 绘制初始曲线
line, = ax.plot(x, np.sin(x), color='blue', linewidth=2)

# 固定坐标轴范围，避免动画过程中坐标轴变化
ax.set_xlim(0, 2 * np.pi)
ax.set_ylim(-1.2, 1.2)

ax.set_xlabel('x')
ax.set_ylabel('sin(x)')
ax.set_title('Sine Wave Animation')
ax.grid(True, alpha=0.3)

def init():
    """设置动画初始状态。"""
    line.set_ydata(np.sin(x))
    return line,

def animate(i):
    """更新第 i 帧。"""
    phase = i * 0.01
    line.set_ydata(np.sin(x + phase))
    return line,

ani = FuncAnimation(
    fig,
    animate,
    frames=628,
    init_func=init,
    interval=20,
    blit=True,
    repeat=True
)

plt.show()




fig, ax = plt.subplots()
camera = Camera(fig)

x = np.arange(0, 2 * np.pi, 0.01)

for i in range(100):
    ax.plot(x, np.sin(x + i / 100), color="blue")
    ax.set_xlim(0, 2 * np.pi)
    ax.set_ylim(-1.2, 1.2)
    ax.grid()
    camera.snap()  # 保存当前画面为一帧

ani = camera.animate(interval=20)
plt.show()