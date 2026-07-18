import pandas as pd

employees = pd.read_csv('employees.csv')
print(employees)
emp = employees.loc[(employees.experience_years < 3) & (employees.department.isin(['EEE', 'BBA']))]
print(emp)
