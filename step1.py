import pandas as pd

# Load the CSV file into a table called df
df = pd.read_csv("customers.csv")

# Show the whole table
print("Full data:")
print(df)

# Count missing values in each column
print("\nMissing values per column:")
print(df.isnull().sum())

# Find rows where age is not realistic
print("\nInvalid ages:")
print(df[(df["age"] < 0) | (df["age"] > 120)])