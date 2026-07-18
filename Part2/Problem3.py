import pandas as pd

employees = pd.read_csv('employees.csv')
print(employees)
emp = employees[(employees['department'] == 'CSE') & (employees['salary'] > 50000)]

print(emp)
