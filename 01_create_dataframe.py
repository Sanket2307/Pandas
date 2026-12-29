import pandas as pd

data = {
    "Name": ["Sanket", "Rahul", "Amit", "Priya"],
    "Age": [23, 24, 22, 23],
    "City": ["Pune", "Mumbai", "Delhi", "Nashik"],
    "Salary": [30000, 40000, 25000, 35000]
}

df = pd.DataFrame(data)

print("Employee Data:")
print(df)

print("\nFirst 2 Rows:")
print(df.head(2))

print("\nData Information:")
print(df.info())