import pandas as pd
employees = pd.read_csv('employees.csv')
emp=employees.loc[(employees['salary'] > 40000) & (employees['department'].isin(['CSE','BBA']))]
print(emp)