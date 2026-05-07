import pandas as pd

df = pd.read_csv("data/data.csv")

df = df.dropna()

df.to_csv("data/processed.csv", index=False)

print("Preprocessing completed")