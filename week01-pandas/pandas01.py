import pandas as pd
import numpy as np
s=pd.Series([1,2,3,4,5,6,7,8,9,10])
dates=pd.date_range('20130101',periods=6)
# print(dates)
df=pd.DataFrame(np.random.randn(6,4),index=dates,columns=['A','B',"C",'D'])
# print(df)
df1=pd.DataFrame(np.arange(12).reshape((3,4)))
# print(df1)
# df2 = pd.DataFrame({
#     'A': 1.,
#     'B': pd.Timestamp('20130102'),
#     'C': pd.Series(1, index=list(range(4)), dtype='float32'),
#     'D': np.array([3] * 4, dtype='int32'),
#     'E': pd.Categorical(["test", "train", "test", "train"]),
#     'F': 'foo'
# })

df2 = pd.DataFrame({
    'A': 1.,
    'B': pd.Timestamp('20130102'),
    'C': pd.Series(1, index=list(range(4)), dtype='float32'),
    'D': np.array([3] * 4, dtype='int32'),
    'E': pd.Categorical(["test", "train", "test", "train"]),
    'F': 'foo'
}, index=['第一行', '第二行', '第三行', '第四行'])
df2.index.name = '编号'
# print(df2)
# print(df2.dtypes)
# print("---------------------------")
# print(df2.head())#查看前几行数据默认为5
# print("---------------------------")
# print(df2.index)
# print("---------------------------")
# print(df2.columns)
# print("---------------------------")
# print(df2.columns.values)
# print("---------------------------")
# print(df2.describe())
print(df2.sort_index(axis=1, ascending=False))
print(df2.sort_index(axis=0, ascending=False))
print(df2.sort_values(by='E', ascending=False))