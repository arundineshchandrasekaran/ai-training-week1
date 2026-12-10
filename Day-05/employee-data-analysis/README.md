# Employee Data Analysis

## Project Overview
This project analyzes employee attrition using Python and data visualization techniques.

The objective is to identify employee attrition patterns and provide recommendations to improve employee retention.

## Dataset
IBM HR Employee Attrition Dataset.

- Total employees: 1,470
- Employees left: 237
- Overall attrition rate: 16.12%

## Project Structure

```text
employee-data-analysis/
+-- data/
¦   +-- WA_Fn-UseC_-HR-Employee-Attrition.csv
+-- notebooks/
¦   +-- employee_data_visualisation.ipynb
+-- reports/
¦   +-- figures/
¦   +-- employee_attrition_report.html
+-- requirements.txt
+-- README.md
```

## Requirements
- Python 3
- pandas
- numpy
- matplotlib
- seaborn
- jupyter
- nbconvert
- streamlit

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

## How to Run

1. Clone the repository.
2. Open the project folder.
3. Install dependencies.
4. Start Jupyter Notebook:

```bash
python -m jupyter notebook
```

5. Open notebooks/employee_data_visualisation.ipynb.
6. Run all notebook cells.

## Generate HTML Report

Run:

```bash
python -m jupyter nbconvert --to html notebooks/employee_data_visualisation.ipynb --output employee_attrition_report.html --output-dir reports
```

## Key Findings

- Overall attrition rate: 16.12%.
- Sales department has the highest attrition rate: 20.63%.
- Employees working overtime have a higher attrition rate: 30.53%.

## Recommendations

- Review overtime and workload distribution.
- Improve employee retention strategies, particularly in Sales.

## Report

The generated HTML report is available at:

reports/employee_attrition_report.html
