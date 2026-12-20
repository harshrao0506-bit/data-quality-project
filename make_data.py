import pandas as pd

df = pd.DataFrame({
    "name":   ["Rahul Sharma", "Priya Nair", "Rahul Sharmaa", "Amit Kumar", "Sneha Rao", "Karan Mehta"],
    "age":    [28, 34, 28, 250, 31, 29],
    "salary": [50000, 52000, 50000, 51000, 5000000, 49000],
    "email":  ["r@x.com", "p@x.com", None, "a@x.com", "s@x.com", "k@x.com"],
})

df.to_csv("customers.csv", index=False)
print("customers.csv created")