import numpy as np
A = np.array([1,1,1])
B = np.array([2,2,2])
# print(np.add(A,B))
# print(np.subtract(A,B))
# print(np.multiply(A,B))
# print(np.divide(A,B))
# print(np.power(A,B))
C=np.vstack((A,B))#vertical stack垂直合并
D=np.hstack((A,B))#horizontal stack水平合并
# print(C)
# print(D)
# print(A.shape)
# print(A[np.newaxis,:])
# print(A[:,np.newaxis])
E=np.concatenate((A,B,B,A),axis=0)
print(E)
F=np.concatenate((A,B,B,A),axis=1)#报错   维度为0无法进行axis=1
print(F)
# 方法一：使用 reshape(-1, 1) 添加一个新轴
F = np.concatenate((A.reshape(-1,1), B.reshape(-1,1), B.reshape(-1,1), A.reshape(-1,1)), axis=1)

# 方法二：使用 np.newaxis 直接增加维度
F = np.concatenate((A[:, np.newaxis], B[:, np.newaxis], B[:, np.newaxis], A[:, np.newaxis]), axis=1)

# 方法三：使用 np.column_stack 或 np.c_[] 更方便
F = np.column_stack((A, B, B, A))   # 或者 np.c_[A, B, B, A]