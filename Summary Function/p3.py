import pandas as pd

employees = pd.read_csv('employees.csv')
emp_city = employees['city'].str[:3].str.upper()
print(emp_city + "-" + employees['department'])
