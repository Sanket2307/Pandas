import pandas as pd

data = {
    "Name": ["Amit", "Rahul", "Amit", "Priya", "Rahul"],
    "Age": [24, 25, 24, 26, 25],
    "City": ["Pune", "Mumbai", "Pune", "Nashik", "Mumbai"]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

print("\nDuplicate Records:")
print(df[df.duplicated()])

df = df.drop_duplicates()

print("\nDataset After Removing Duplicates:")
print(df)