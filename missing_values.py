import pandas as pd

data = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Rohit"],
    "Age": [24, None, 25, 28, None],
    "Salary": [45000, 35000, None, 60000, 40000]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())

df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

print("\nCleaned Dataset:")
print(df)u