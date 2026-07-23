import numpy as np
A = np.arange(12).reshape((3, 4))
print(A)
print(np.split(A, 2, axis=1))
print(np.split(A, 3, axis=0))
print(np.vsplit(A, 3))#axis=0表示纵轴，axis=1 表示横轴
print(np.hsplit(A, 2))