
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned employee data
df = pd.read_csv("cleaned_employees.csv")

# Create output folder
import os
os.makedirs("reports/figures", exist_ok=True)

# --------------------------------
# 1. BAR CHART
# Average salary by department
# --------------------------------

avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))
plt.bar(avg_salary.index, avg_salary.values, label="Average Salary")

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()

plt.tight_layout()
plt.savefig("reports/figures/bar_chart.png")
plt.show()
plt.close()

print("Bar chart: IT has the highest average salary.")


# --------------------------------
# 2. HISTOGRAM
# Salary distribution
# --------------------------------

plt.figure(figsize=(8, 5))

plt.hist(
    df["salary"],
    bins=5,
    label="Employee Salaries",
    edgecolor="black"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend()

plt.tight_layout()
plt.savefig("reports/figures/histogram.png")
plt.show()
plt.close()

print("Histogram: Most employees earn between 30000 and 60000.")


# --------------------------------
# 3. SCATTER PLOT
# Employee ID vs Salary
# --------------------------------

plt.figure(figsize=(8, 5))

plt.scatter(
    df["id"],
    df["salary"],
    label="Employee Salary"
)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()

plt.tight_layout()
plt.savefig("reports/figures/scatter_plot.png")
plt.show()
plt.close()

print("Scatter plot: Employee 5 has the highest salary.")


# --------------------------------
# 4. LINE CHART
# Salary trend
# --------------------------------

plt.figure(figsize=(8, 5))

plt.plot(
    df["id"],
    df["salary"],
    marker="o",
    label="Salary Trend"
)

plt.title("Employee Salary Trend")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()

plt.tight_layout()
plt.savefig("reports/figures/line_chart.png")
plt.show()
plt.close()

print("Line chart: Employee salaries vary across employee IDs.")

print("\nAll four charts saved successfully!")
