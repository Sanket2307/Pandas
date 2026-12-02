import pandas as pd

# Creating employee dataset
data = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Rohit", "Neha"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "Finance"],
    "Age": [24, 28, 25, 30, 27, 26],
    "Salary": [45000, 35000, 55000, 60000, 40000, 50000],
    "Experience": [2, 4, 3, 6, 3, 4]
}

df = pd.DataFrame(data)

# 1. Display employee dataset
print("Employee Dataset:")
print(df)

# 2. Display first three records
print("\nFirst Three Records:")
print(df.head(3))

# 3. Calculate average salary
print("\nAverage Salary:")
print(df["Salary"].mean())

# 4. Find highest salary
print("\nHighest Salary:")
print(df["Salary"].max())

# 5. Employees earning more than 45000
print("\nHigh Salary Employees:")
print(df[df["Salary"] > 45000])

# 6. Department-wise average salary
print("\nDepartment-wise Average Salary:")
print(df.groupby("Department")["Salary"].mean())

# 7. Sort employees by salary
print("\nEmployees Sorted by Salary:")
print(df.sort_values("Salary", ascending=False))

# 8. Calculate 10% salary increment
df["Updated_Salary"] = df["Salary"] * 1.10

# 9. Display updated dataset
print("\nUpdated Employee Dataset:")
print(df)

# 10. Export dataset to CSV
df.to_csv("employee_analysis.csv", index=False)

print("\nCSV File Created Successfully!")