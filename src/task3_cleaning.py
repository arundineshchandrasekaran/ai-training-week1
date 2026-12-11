
import pandas as pd

# Load employee data
df = pd.read_csv("employees.csv")

# Introduce two missing salary values
df.loc[1, "salary"] = None
df.loc[4, "salary"] = None

# Add one duplicate row
df = pd.concat([df, df.iloc[[0]]], ignore_index=True)

print("Data before cleaning:")
print(df)

print("\nMissing salary count:")
print(df["salary"].isnull().sum())

print("\nDuplicate row count:")
print(df.duplicated().sum())

# Fill missing salaries using median
median_salary = df["salary"].median()
df["salary"] = df["salary"].fillna(median_salary)

# Remove duplicate rows
df = df.drop_duplicates()

# Correct data types
df["id"] = df["id"].astype(int)
df["salary"] = df["salary"].astype(int)

# Reset index
df = df.reset_index(drop=True)

print("\nData after cleaning:")
print(df)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nDuplicate rows after cleaning:")
print(df.duplicated().sum())

print("\nCorrected data types:")
print(df.dtypes)

# Save cleaned data
df.to_csv("cleaned_employees.csv", index=False)

print("\nCleaned data saved successfully!")
