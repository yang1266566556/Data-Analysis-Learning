# import pandas as pd
#
# data=pd.read_csv(r"D:\Data-Analysis-Learning\week01-pandas\我国各省主要经济指标.csv")
# print(data)
#
# data.to_pickle('economy.pickle')

import pandas as pd
import pickle

# 1. 读取 CSV 文件，得到 DataFrame
df = pd.read_csv(
    r"D:\Data-Analysis-Learning\week01-pandas\我国各省主要经济指标.csv",
    encoding="utf-8",
)

# 2. 保存 df 到 data.pkl 文件
with open("data.pkl", "wb") as f:
    pickle.dump(df, f)

# 3. 再从 data.pkl 文件中读回来
with open("data.pkl", "rb") as f:
    obj = pickle.load(f)

# 4. 查看读取的结果
print(obj.head())