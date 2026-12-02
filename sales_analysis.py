import pandas as pd

data = {
    "Product": ["Laptop", "Mobile", "Keyboard", "Mouse", "Monitor"],
    "Price": [55000, 20000, 1500, 800, 12000],
    "Quantity": [5, 10, 15, 20, 8]
}

df = pd.DataFrame(data)

df["Revenue"] = df["Price"] * df["Quantity"]

print("Sales Dataset:")
print(df)

print("\nTotal Revenue:")
print(df["Revenue"].sum())

print("\nAverage Revenue:")
print(df["Revenue"].mean())

print("\nBest Selling Product by Quantity:")
print(df.loc[df["Quantity"].idxmax()])

print("\nHighest Revenue Product:")
print(df.loc[df["Revenue"].idxmax()])