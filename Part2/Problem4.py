import pandas as pd

employees = pd.read_csv('employees.csv')
# print(employees)
emp = employees.loc[employees.city.isin(['Dhaka', 'Sylhet'])]
print(emp)
