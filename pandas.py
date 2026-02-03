import pandas as pd
import numpy as np
data = {
 "employee": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank", "Grace", "Helen",
 "Ivan", "Julia", "Kevin", "Laura"],
 "department": ["IT", "HR", "IT", "Finance", "HR", "Finance",
 "IT", "HR", "Finance", "IT", "HR", "Finance"],
 "age": [23, 25, 22, 30, 28, 35, 26, 24, 29, 31, 27, 34],
 "salary": [5000, 4500, 5200, 6000, 4800, 6500,
 5100, 4700, 6200, 5400, 4600, 6800],
 "experience_years": [1, 2, 1, 5, 3, 7, 2, 2, 4, 3, 2, 8]
}
df = pd.DataFrame(data)
#Part 1 – Pandas Refresher 
#1 Display the DataFrame and its shape
print("DataFrame:", df)
print("Shape:", df.shape)
#2 Print column names and data types
print("---- Column name : types ----" )
for col in df.columns:
    print(f"{col} : {df[col].dtype}")
#3 Show first 5 rows and last 5 rows
print("---- First 5 rows ----")
print(df.head())
print("---- Last 5 rows ----")      
print(df.tail())
#4 Check for missing values
print("Missing values per column:")
print(df.isnull().sum())
#5 Sort employees by salary descending
df_sorted = df.sort_values(by='salary', ascending=False)
print("---- Employees sorted by salary (descending) ----")
print(df_sorted)
#Part 2 – Data Analysis (45 min)
#1 Filter employees with salary above average salary
average_salary = df["salary"].mean()
high_earners = df[df["salary"] > average_salary]
print("---- Employees with salary above average ----")
print(high_earners.sort_values(by="salary", ascending=False))
#2 Find average salary per department
dept_avg_salary = df.groupby("department")["salary"].mean()
print("---- Average salary per department ----")
print(dept_avg_salary)
#3 Count employees per department
dep_count = df["department"].value_counts()
print("---- Employee count per department ----")
print(dep_count)
#4 Find employee with highest experience
exp_employee = df[df["experience_years"]==df["experience_years"].max()]
print("---- Employee with highest experience ----")
print(exp_employee)
#5 Create a new column salary_per_year (salary / experience_years)
df["salary_per_year"] = df["salary"] / df["experience_years"]
print("---- DataFrame with salary_per_year column ----")
print(df)  

#Part 3 – Pandas Styling Basics (45 min)
#1 Style salary column with background gradient
#2 Highlight highest salary in green
#3 Highlight lowest salary in red
styled_df = df.style.background_gradient(subset=["salary"], cmap="RdYlGn") \
    .highlight_max(subset=["salary"], color="green") \
    .highlight_min(subset=["salary"], color="red")
#4 Format salary as currency
styled_df= styled_df.format({"salary": "${:,.2f}", "salary_per_year": "${:,.2f}"})
#5 Hide index using pandas style
styled_df = styled_df.hide()
print("---- Styled DataFrame ----")     
print(styled_df)

#Part 4 – Advanced Styling & Reporting (45 min)
#1 Style average salary per department table
#2 Highlight departments with average salary > 6000
#3 Add table caption
#4 Apply multiple styles at once
report = dept_avg_salary.to_frame().style \
    .map(lambda x: 'background-color: yellow' if x > 6000 else '', subset=['salary']) \
    .set_caption("Average Salary per Department") \
    .format({"salary": "${:,.2f}"}) \
    .hide()
# 5. Explain why styling matters (Part 4, Step 5)
# Styling is crucial because it helps stakeholders quickly identify trends,
# highlights critical business thresholds (like salaries > 6000), 
# and makes technical data accessible to non-technical audiences.
# Display the final report
report
