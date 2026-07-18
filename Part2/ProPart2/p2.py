import pandas as pd
employees = pd.read_csv('employees.csv')
position=employees.columns
print(position)
emp=employees.iloc[:,[1,5]]
print(emp)