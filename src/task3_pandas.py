
import pandas as pd

# Load employee CSV file
df = pd.read_csv("employees.csv")

# Display complete employee data
print("Employee Data:")
print(df)

# Display DataFrame information
print("\nDataFrame Information:")
df.info()

# Statistical description
print("\nStatistical Description:")
print(df.describe())

# Using loc (select rows by labels)
print("\nUsing loc:")
print(df.loc[0:2, ["name", "department", "salary"]])

# Using iloc (select rows by position)
print("\nUsing iloc:")
print(df.iloc[0:3, 0:3])

# Filter employees with salary above 50000
print("\nEmployees with salary above 50000:")
print(df[df["salary"] > 50000])

# Filter IT department employees
print("\nIT Department Employees:")
print(df[df["department"] == "IT"])

# Filter Chennai employees
print("\nEmployees from Chennai:")
print(df[df["city"] == "Chennai"])
