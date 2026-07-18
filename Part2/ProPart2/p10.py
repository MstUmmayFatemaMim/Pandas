import pandas as pd

employees = pd.read_csv('employees.csv')
print(employees)

emp = employees.loc[(employees['emp_id'] >= 103) & (employees['emp_id'] <= 106), ['name', 'department', 'salary']]

print(emp)
