import pandas as pd

employees = pd.read_csv('employees.csv')
print(employees)
emp=employees.loc[(employees['department']=='CSE') & (employees['experience_years']>4)]
print(emp)