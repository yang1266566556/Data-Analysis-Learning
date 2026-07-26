import pandas as pd
import numpy as np
dates = pd.date_range('20130101', periods=6)
df=pd.DataFrame(np.arange(24).reshape((6,4)),index=dates, columns=['A','B','C','D'])
print(df)
# df.iloc[0,0]=1
# df.loc['20130101','B']=2
# df.loc[df.A>4,'B']=3
# df['F']=np.nan
# df['G']=pd.Series(np.arange(len(df))+1)
#print(df)
df.iloc[0,1]=np.nan
df.iloc[1,2]=np.nan
# print(df.dropna())#会输出浮点数因为普通整数列无法存储NaN所以转化成了float64
# print(df.dropna(axis=1,how='all'))
# print(df.dropna(axis=1,how='any'))
# print(df.isnull().sum())#求每一列中有多少缺失值
# print(df[df.isnull().any(axis=1)])
# print(df[df.isnull().all(axis=1)])
mask=df.isnull()
df[mask]=0
print(df)
