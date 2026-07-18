import pandas as pd
employees = pd.read_csv('employees.csv')
emp=employees.loc[employees['salary'].isnull() & (employees['department'].isin(['CSE','EEE']))]
print(emp)