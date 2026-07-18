import pandas as pd

employees=pd.read_csv('employees.csv')
print(employees)
emp=employees.groupby('department').department.count()
print(emp)