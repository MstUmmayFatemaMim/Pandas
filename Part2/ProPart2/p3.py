import pandas as pd

employees = pd.read_csv('employees.csv')
print(employees)
emp = employees.loc[employees['department'] == 'CSE', ['emp_id', 'salary']]
print(emp)
