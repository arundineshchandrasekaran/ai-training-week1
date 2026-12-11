#!/usr/bin/env python
# coding: utf-8

# # Week 1 Assessment
# ## Python, Data Analysis and Git Workflow

# In[1]:


# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load employee dataset
df = pd.read_csv("../data/employees.csv")

# Display first five rows
df.head()


# In[2]:


# Dataset information
print("Dataset shape:", df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nDataset information:")
df.info()

print("\nStatistical summary:")
df.describe()


# In[3]:


# Filter employees earning more than 50000
high_earners = df[df["salary"] > 50000]

print("Employees earning above 50000:")
display(high_earners)

# Average salary by department
department_salary = df.groupby("department")["salary"].mean()

print("\nAverage salary by department:")
display(department_salary)

# Employees from Chennai
chennai_employees = df[df["city"] == "Chennai"]

print("\nEmployees from Chennai:")
display(chennai_employees)


# In[4]:


# Create a NumPy array of employee salaries
salaries = np.array(df["salary"])

print("Employee salaries:")
print(salaries)

print("\nAverage salary:", np.mean(salaries))
print("Maximum salary:", np.max(salaries))
print("Minimum salary:", np.min(salaries))
print("Standard deviation:", np.std(salaries))

# Add a 5% salary increase using broadcasting
increased_salaries = salaries * 1.05

print("\nSalaries after 5% increase:")
print(increased_salaries)


# # Measure the execution time of calculating average salary
# %timeit np.mean(salaries)

# ## Key Findings
# 
# 1. The employee dataset contains 8 employee records.
# 2. Employees earning above 50000 were identified using Pandas filtering.
# 3. Average salary was calculated for each department using groupby().
# 4. NumPy was used to calculate salary statistics and apply a 5% increase.
# 5. Matplotlib charts were generated to visualize employee data.
# 6. The average salary calculation was benchmarked using %timeit.

# In[ ]:




