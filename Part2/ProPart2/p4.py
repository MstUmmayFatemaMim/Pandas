import pandas as pd

employees = pd.read_csv('employees.csv')
print(employees)

emp=employees.loc[(employees.salary > 50000),['name','salary']]
print(emp)