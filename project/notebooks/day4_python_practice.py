#!/usr/bin/env python
# coding: utf-8

# # Python Performance Comparison
# ## List Comprehension vs For Loop
# 
# This notebook compares the execution time of two ways
# to create a list in Python.

# In[1]:


numbers = list(range(1000))


# In[2]:


get_ipython().run_line_magic('timeit', '[x * 2 for x in numbers]')


# In[3]:


get_ipython().run_cell_magic('timeit', '', 'result = []\nfor x in numbers:\n    result.append(x * 2)\n')


# ## Performance Comparison
# 
# - List comprehension: 57.7 μs
# - For loop: 51.2 μs
# - The normal for loop was slightly faster in this test.
# - Execution times can vary between runs.

# ## When to Use Jupyter Notebook and Python Files
# 
# 1. Jupyter Notebook is useful for data analysis and experimentation.
# 2. It allows us to run code cell by cell and view results immediately.
# 3. Python (.py) files are useful for building reusable programs and applications.
# 4. Python files are easier to organize for larger projects and automation.

# In[ ]:




