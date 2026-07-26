import pandas as pd
import numpy as np
dates = pd.date_range('20130101', periods=6)
df=pd.DataFrame(np.arange(24).reshape((6,4)),index=dates, columns=['A','B','C','D'])
print(df)
# print(df.loc['20130101','A'])
# print(df['A'],df.A)
# print(df[0:3])

# print(df.loc['20130101','A'])
# print(df.loc[:,['A','B']])
# print(df.iloc[3])
# print(df.iloc[1:3])
# print(df.iloc[3,1:3])

print(df[df.A>7])
print([(df['A'] > 7) & (df['B'] < 20)])
print(df[(df['A'] > 7) & (df['B'] < 20)])