import pandas as pd
from sklearn.ensemble import IsolationForest

# Load the CSV file
df = pd.read_csv("customers.csv")

# Create the machine learning model
model = IsolationForest(contamination=0.35, random_state=0)

# Train the model and flag each row (-1 = suspicious, 1 = normal)
df["anomaly"] = model.fit_predict(df[["age", "salary"]])

# Show only the suspicious rows
print("Suspicious rows:")
print(df[df["anomaly"] == -1])