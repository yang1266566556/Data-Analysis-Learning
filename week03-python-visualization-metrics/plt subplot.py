import matplotlib.pyplot as plt
import numpy as np
# plt.figure()
#
# plt.subplot(2, 1, 1)
# plt.plot([0, 1], [0, 1])
#
# plt.subplot(2, 3, 4)
# plt.plot([0, 1], [0, 2])
#
# plt.subplot(235)
# plt.plot([0, 1], [0, 3])
#
# plt.subplot(236)
# plt.plot([0, 1], [0, 4])
#
# plt.show()





# 创建画布
fig = plt.figure(figsize=(10, 8))

# 生成数据
x = np.linspace(-5, 5, 80)
y = np.linspace(-5, 5, 80)
X, Y = np.meshgrid(x, y)

Z1 = np.sin(np.sqrt(X ** 2 + Y ** 2))
Z2 = np.cos(np.sqrt(X ** 2 + Y ** 2))
Z3 = np.sin(X) + np.cos(Y)
Z4 = X ** 2 + Y ** 2

# 第 1 个 3D 图：左上
ax1 = fig.add_subplot(2, 2, 1, projection='3d')
ax1.plot_surface(X, Y, Z1, cmap='rainbow')
ax1.set_title("3D picture1")
ax1.set_xlabel("X")
ax1.set_ylabel("Y")
ax1.set_zlabel("Z")

# 第 2 个 3D 图：右上
ax2 = fig.add_subplot(2, 2, 2, projection='3d')
ax2.plot_surface(X, Y, Z2, cmap='viridis')
ax2.set_title("3D picture2")
ax2.set_xlabel("X")
ax2.set_ylabel("Y")
ax2.set_zlabel("Z")

# 第 3 个 3D 图：左下
ax3 = fig.add_subplot(2, 2, 3, projection='3d')
ax3.plot_surface(X, Y, Z3, cmap='plasma')
ax3.set_title("3D picture3")
ax3.set_xlabel("X")
ax3.set_ylabel("Y")
ax3.set_zlabel("Z")

# 第 4 个 3D 图：右下
ax4 = fig.add_subplot(2, 2, 4, projection='3d')
ax4.plot_surface(X, Y, Z4, cmap='coolwarm')
ax4.set_title("3D picture4")
ax4.set_xlabel("X")
ax4.set_ylabel("Y")
ax4.set_zlabel("Z")

# 自动调整布局
plt.tight_layout()

# 显示图像
plt.show()