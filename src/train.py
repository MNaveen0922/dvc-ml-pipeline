import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

df = pd.read_csv("data/processed.csv")

X = df[["experience"]]
y = df["salary"]

model = LinearRegression()

model.fit(X, y)

joblib.dump(model, "model/model.pkl")

print("Training completed")