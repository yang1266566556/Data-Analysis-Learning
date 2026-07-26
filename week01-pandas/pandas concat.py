import pandas as pd
import numpy as np
from pandas.core.methods.selectn import DataFrame

# df1=pd.DataFrame(np.ones((3,4))*0, columns=['a','b','c','d'])
# df2=pd.DataFrame(np.ones((3,4))*1, columns=['a','b','c','d'])
# df3=pd.DataFrame(np.ones((3,4))*2, columns=['a','b','c','d'])

# res=pd.concat([df1,df2,df3],ignore_index=True)
# print(res)


# df1=pd.DataFrame(np.ones((3,4))*0, columns=['a','b','c','d'], index=[1,2,3])
# df2=pd.DataFrame(np.ones((3,4))*1, columns=['b','c','d','e'], index=[2,3,4])
# df3=pd.DataFrame(np.ones((3,4))*2, columns=['a','b','c','d'])
#
# res=pd.concat([df1,df2],ignore_index=True,join='inner')#内连接
# res1=pd.concat([df1,df2],ignore_index=True,join='outer')#外连接
# print(res)
# print(res1)

df1=pd.DataFrame(np.ones((3,4))*0, columns=['a','b','c','d'])
df2=pd.DataFrame(np.ones((3,4))*1, columns=['a','b','c','d'])
df3=pd.DataFrame(np.ones((3,4))*2, columns=['a','b','c','d'])
res=df1.append([df2,df3],ignore_index=True)#老版本的用法，新版报错
print(res)





