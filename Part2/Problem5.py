import pandas as pd

employees = pd.read_csv('employees.csv')
print(employees)

emp = employees.loc[employees.salary.notnull()]
print(emp)

employees['bonus_eligible'] = 'Yes'
print(employees)
