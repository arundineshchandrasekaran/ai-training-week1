
import pandas as pd

# Load cleaned employee data
employees = pd.read_csv("cleaned_employees.csv")

# Load department data
departments = pd.read_csv("departments.csv")

# Groupby and aggregation
summary = employees.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)

print("Department Summary:")
print(summary)

# Inner merge
inner_join = pd.merge(
    employees, departments,
    on="department",
    how="inner"
)

print("\nINNER JOIN:")
print(inner_join)

# Left merge
left_join = pd.merge(
    employees, departments,
    on="department",
    how="left"
)

print("\nLEFT JOIN:")
print(left_join)

# Outer merge
outer_join = pd.merge(
    employees, departments,
    on="department",
    how="outer",
    indicator=True
)

print("\nOUTER JOIN:")
print(outer_join)

# Find departments without employees
no_employees = outer_join[
    outer_join["_merge"] == "right_only"
]["department"].unique()

print("\nDepartments with no employees:")
print(no_employees)
