import pandas as pd

df = pd.read_excel("../Data/superstore.xls")

print(df.head())
print(df.columns)
print(df.shape)