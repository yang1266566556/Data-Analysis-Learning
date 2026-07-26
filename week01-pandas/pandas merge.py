import pandas as pd
# left = pd.DataFrame({
#     'key': ['K0', 'K1', 'K2', 'K3'],
#     'A': ['A0', 'A1', 'A2', 'A3'],
#     'B': ['B0', 'B1', 'B2', 'B3']
# })
#
# right = pd.DataFrame({
#     'key': ['K0', 'K1', 'K2', 'K3'],
#     'C': ['C0', 'C1', 'C2', 'C3'],
#     'D': ['D0', 'D1', 'D2', 'D3']
# })
# merged = pd.merge(left, right, on='key')
# print(merged)
# print(left.info())#表格基本信息
# print(right.info())


# left = pd.DataFrame({
#     'key1': ['K0', 'K0', 'K1', 'K2'],
#     'key2': ['K0', 'K1', 'K0', 'K1'],
#     'A': ['A0', 'A1', 'A2', 'A3'],
#     'B': ['B0', 'B1', 'B2', 'B3']
# })
#
# right = pd.DataFrame({
#     'key1': ['K0', 'K1', 'K1', 'K2'],
#     'key2': ['K0', 'K0', 'K0', 'K0'],
#     'C': ['C0', 'C1', 'C2', 'C3'],
#     'D': ['D0', 'D1', 'D2', 'D3']
# })

#how{‘left’, ‘right’, ‘outer’, ‘inner’, ‘cross’}, default ‘inner’




# res=pd.merge(left,right,on=['key1','key2'])
# print(res)
# res1=pd.merge(left,right,on=['key1','key2'],how='left')
# res2=pd.merge(left,right,on=['key1','key2'],how='right')
# res3=pd.merge(left,right,on=['key1','key2'],how='outer')
# res4=pd.merge(left,right,how='cross')
# print(res1)
# print(res2)
# print(res3)
# print(res4)

# indicator
df1= pd.DataFrame({'col1':[0,1],'col_left':['a','b']})
df2= pd.DataFrame({'col1':[1,2,2],'col_right':[2,2,2]})
# print(df1)
# print(df2)
res= pd.merge(df1,df2,on='col1',how='outer',indicator=True)

# give the indicator a custom name
# print(res)
# res11= pd.merge(df1,df2,on='col1',how='outer',indicator='indicator')
# print(res11)


# merged by index

left = pd.DataFrame({
    'A': ['A0', 'A1', 'A2'],
    'B': ['B0', 'B1', 'B2']
}, index=['K0', 'K1', 'K2'])

right = pd.DataFrame({
    'C': ['C0', 'C2', 'C3'],
    'D': ['D0', 'D2', 'D3']
}, index=['K0', 'K2', 'K3'])

print(left)
print(right)

# left_index and right_index

# res1=pd.merge(left,right,left_index=True,right_index=True,how='outer')
# print(res1)
# res2=pd.merge(left,right,left_index=True,right_index=True,how='inner')
# print(res2)


# handle overlapping

boys = pd.DataFrame({
    'k': ['K0', 'K1', 'K2'],
    'age': [1, 2, 3]
})

girls = pd.DataFrame({
    'k': ['K0', 'K0', 'K3'],
    'age': [4, 5, 6]
})

result = pd.merge(
    boys,
    girls,
    on='k',
    suffixes=['_boy', '_girl'],#用于处理左右两个 DataFrame 中同名非连接列的参数。
    how='inner'
)
print(result)
result1=pd.merge(
    boys,
    girls,
    on='k',
    suffixes=['_boy', '_girl'],#用于处理左右两个 DataFrame 中同名非连接列的参数。
    how='outer'
)
print(result1)