import pandas as pd
import joblib
from sklearn.metrics import mean_squared_error

df = pd.read_csv("data/processed.csv")

X = df[["experience"]]
y = df["salary"]

model = joblib.load("model/model.pkl")

predictions = model.predict(X)

mse = mean_squared_error(y, predictions)

with open("metrics.txt", "w") as f:
    f.write(f"MSE: {mse}")

print("Evaluation completed")