"""D4: merge, concat, and join practice."""

import pandas as pd


orders = pd.DataFrame({"order_id": [1, 2, 3], "user_id": [101, 102, 103], "amount": [99, 149, 80]})
users = pd.DataFrame({"user_id": [101, 102, 104], "city": ["Shanghai", "Beijing", "Shenzhen"]})

print("inner join")
print(orders.merge(users, on="user_id", how="inner"))

print("left join")
print(orders.merge(users, on="user_id", how="left"))

print("outer join")
print(orders.merge(users, on="user_id", how="outer"))
