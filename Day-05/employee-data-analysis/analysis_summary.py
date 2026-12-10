import pandas as pd

df = pd.read_csv("data/WA_Fn-UseC_-HR-Employee-Attrition.csv")

print("\nTOTAL EMPLOYEES:", len(df))
print("\nATTRITION COUNT:")
print(df["Attrition"].value_counts())

print("\nATTRITION RATE:")
print(round((df["Attrition"] == "Yes").mean() * 100, 2), "%")

print("\nATTRITION BY DEPARTMENT:")
print(df.groupby("Department")["Attrition"].apply(
    lambda x: round((x == "Yes").mean() * 100, 2)
))

print("\nATTRITION BY OVERTIME:")
print(df.groupby("OverTime")["Attrition"].apply(
    lambda x: round((x == "Yes").mean() * 100, 2)
))

print("\nAVERAGE AGE:")
print(round(df["Age"].mean(), 2))

