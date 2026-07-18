import pandas as pd

employees = pd.read_csv('employees.csv')
print(employees)
employees['salary_gap'] = (employees['experience_years'] * 10000 + 30000) - employees['salary']
print(employees)
