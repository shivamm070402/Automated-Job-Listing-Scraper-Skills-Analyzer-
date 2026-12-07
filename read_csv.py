import pandas as pd

df = pd.read_csv("data/internshala_jobs.csv")

print(df.shape)
print(df.columns)
print(df.head(10))