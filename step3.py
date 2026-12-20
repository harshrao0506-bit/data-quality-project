import pandas as pd
from rapidfuzz import fuzz

# Load the CSV file
df = pd.read_csv("customers.csv")

# Put all names in a list
names = df["name"].tolist()

print("Possible duplicates:")

# Compare every name with every other name
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        score = fuzz.ratio(names[i], names[j])
        if score > 90:
            print(names[i], "and", names[j], "- similarity:", round(score))