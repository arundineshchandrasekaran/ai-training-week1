
# Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("employees.csv")

# Calculate average salary per department
average_salary = df.groupby("department")["salary"].mean()

# Print average salary
print(average_salary)

# Create bar chart
plt.figure(figsize=(8, 5))

bars = plt.bar(
    average_salary.index,
    average_salary.values,
    color="skyblue"
)

# Add title and labels
plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

# Display values on bars
plt.bar_label(bars, fmt="%.2f")

# Save chart
plt.savefig("average_salary_department.png")

# Display chart
plt.show()


# ==================================
# CHART 2: HISTOGRAM
# ==================================

plt.figure(figsize=(8, 5))

plt.hist(
    df["salary"],
    bins=5,
    color="orange",
    edgecolor="black"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")

plt.savefig("salary_histogram.png")

plt.show()


# ==================================
# CHART 3: SCATTER PLOT
# ==================================

plt.figure(figsize=(8, 5))

# Group employees by department
for department, group in df.groupby("department"):

    plt.scatter(
        group["id"],
        group["salary"],
        label=department
    )

# Add title and labels
plt.title("Employee ID vs Salary by Department")
plt.xlabel("Employee ID")
plt.ylabel("Salary")

# Add legend
plt.legend(title="Department")

# Save chart
plt.savefig("employee_scatter.png")

# Display chart
plt.show()


# ==================================
# CHART 4: LINE CHART
# ==================================

# Monthly sales data
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

sales = [12, 15, 14, 18, 22, 25]

# Create chart area
plt.figure(figsize=(8, 5))

# Draw line chart with markers
plt.plot(
    months,
    sales,
    marker="o",
    color="green",
    linestyle="-"
)

# Add title and labels
plt.title("Monthly Sales (January to June)")
plt.xlabel("Month")
plt.ylabel("Sales")

# Display grid
plt.grid(True)

# Save chart
plt.savefig("monthly_sales.png")

# Display chart
plt.show()
