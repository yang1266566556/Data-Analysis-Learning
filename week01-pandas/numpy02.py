import numpy as np
a=np.array([10,20,30,40])
b=np.arange(10)
c=b**2
d=10*np.sin(b)
print(c,d)
print(b<3)

a1=np.array([[1,1],[0,1]])
b1=b=np.arange(4).reshape((2,2))
c1=a1+b1
c2=a1-b1
c3=a1*b1
c_dot=np.dot(a1,b1)
print(c1)
print(c2)
print(c3)
print(c_dot)


f=np.random.random((2,4))
print(f)
print(np.sum(f))
print(np.mean(f))
print(np.std(f))#标准差
print(np.median(f))#中位数
print(np.min(f))
print(np.max(f))
print(np.sum(f,axis=1))#0列1行
print(np.mean(f,axis=0))
print(np.std(f,axis=0))
