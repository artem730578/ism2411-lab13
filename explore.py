# Reflection
# 1. A boolean filter checks a condition for every row (True or False)
#    and keeps only the rows where the answer is True. For example,
#    df[df["region"] == "South"] keeps only the orders from the South.
#
# 2. df["revenue"] (single brackets) returns a Series - one column of values.
#    df[["revenue"]] (double brackets) returns a DataFrame - a table with
#    one column. It matters when a method expects a table, for example
#    when selecting several columns or saving with to_csv.
#
# 3. The most compelling reason to use pandas over Excel is that every step
#    is written in code, so I can rerun the whole analysis on new data in
#    seconds and get the same result. It also handles thousands or millions
#    of rows without slowing down.

import pandas as pd

df = pd.read_csv("data/retail_sales.csv")

print("-- Exercise 1 --")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

print("-- Exercise 2 --")
south = df[df["region"] == "South"]
print(len(south))
print(south.head())


print("-- Exercise 3 --")
top5 = df.sort_values("revenue", ascending=False).head(5)
print(top5)

print("-- Exercise 4 --")
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(len(big_south))
print(big_south.head())

print("-- Exercise 5 --")
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print(df["per_unit"].mean())

print("-- Exercise 6 --")
print(df["region"].unique())
print(df["region"].value_counts())


print("-- Exercise 7 --")
subset = df[["region", "product", "revenue"]]
print(subset.shape)

print("-- Exercise 8 --")
df.to_csv("data/explored.csv", index=False)
print("Saved data/explored.csv")

