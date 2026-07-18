import pandas as pd

employees = pd.read_csv('employees.csv')
emp = employees.loc[(employees.experience_years < 3) & (employees['city'] != 'Dhaka'),['name','city','experience_years']]
print(emp)
