import numpy as np
A=np.arange(2,14).reshape((3,4))
print(A)
print(np.argmax(A))
print(np.argmin(A))
print(np.argsort(A))#排序后下表
print(np.sort(A))#排序
print(np.sort(A, axis=None))#整体排序
print(np.sort(A.flatten()))#降维排序
print(np.cumsum(A))#累加
print(np.diff(A))#累差
print(np.nonzero(A))#返回所有非零元素索引
print(A.T)#转置
B=np.arange(14,2,-1).reshape((3,4))
print(B)
print(np.sort(B))#逐行排序
print(np.clip(B,5,9))#清洗数据,>9全部变为9,<5全部变为5
