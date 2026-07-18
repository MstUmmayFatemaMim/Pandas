import pandas as pd
employees=pd.read_csv('employees.csv')
# emp=employees.loc[employees.salary.isnull()]
# print(emp)
emp=employees.loc[employees.salary.notnull(),['name','department','salary']]
print(emp)