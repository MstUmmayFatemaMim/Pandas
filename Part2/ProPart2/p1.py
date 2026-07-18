import pandas as pd
employees = pd.read_csv('employees.csv')
emp=employees.iloc[:3]
print(emp)