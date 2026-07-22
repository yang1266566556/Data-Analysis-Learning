import numpy as np
array=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(array)
print('number of dim:',array.ndim)
print('shape of array:',array.shape)
print('size:',array.size)


a=np.array([[1,2,3],[4,5,6],[7,8,9]],dtype=np.int64)
b=np.array([[1,2,3],[4,5,6],[7,8,9]],dtype=np.float64)
print(a.dtype,b.dtype)
c=np.zeros_like(a,dtype=np.float64)
d=np.ones((3,4),dtype=np.float64)
e=np.zeros((3,4),dtype=np.float64)

a1=np.arange(10,20,2)
a2 = np.arange(10, 22).reshape(3, 4)
a3=np.linspace(1,10,6).reshape((2,3))# 10 到 21，共 12 个元素
print(a1)
print(a2)
print(a3)