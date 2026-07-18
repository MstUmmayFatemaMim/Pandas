import pandas as pd

employees = pd.read_csv('employees.csv')
print(employees)

emp = employees.iloc[:4, [1, 3]]
print(emp)
