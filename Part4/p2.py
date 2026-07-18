import pandas as pd
employees=pd.read_csv('employees.csv')
print(employees)
emp_salary=employees.groupby('department').salary.mean()
print(emp_salary)