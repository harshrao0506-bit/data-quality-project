import pandas as pd
from sklearn.ensemble import IsolationForest
from rapidfuzz import fuzz

# Load the data
df = pd.read_csv("customers.csv")

print("===== DATA QUALITY REPORT =====")
print("Total rows:", len(df))

# Check 1: Missing values
print("\n1. MISSING VALUES")
missing = df.isnull().sum()
print(missing[missing > 0])

# Check 2: Invalid ages
print("\n2. INVALID AGES")
print(df[(df["age"] < 0) | (df["age"] > 120)])

# Check 3: Unusual values (machine learning)
print("\n3. UNUSUAL VALUES (ML)")
model = IsolationForest(contamination=0.35, random_state=0)
df["anomaly"] = model.fit_predict(df[["age", "salary"]])
print(df[df["anomaly"] == -1][["name", "age", "salary"]])

# Check 4: Possible duplicates
print("\n4. POSSIBLE DUPLICATES")
names = df["name"].tolist()
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        score = fuzz.ratio(names[i], names[j])
        if score > 90:
            print(names[i], "and", names[j], "- similarity:", round(score))