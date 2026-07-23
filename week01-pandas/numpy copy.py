import numpy as  np
a=np.arange(4)
print(a)
b=a
c=a
d=b
a[0]=1
print(a is b)#True 引用赋值
print(d is a)#True 看似跟C语言指针有点类似，其实不是，py只是对象引用本质a,b,c,d是一个数组的不同名字没有区别
print(d)
e=a.copy()
e[0]=11
print(e)
