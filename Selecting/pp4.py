import pandas as pd

employees = pd.read_csv('employees.csv')
emp = employees.loc[employees['emp_id'] == 105].iloc[0]
print(emp['emp_id'])
print(emp['name'])
print(emp['salary'])