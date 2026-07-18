import pandas as pd
employees=pd.read_csv('employees.csv')
emp=employees.loc[(employees.city.isin(['Chittagong','Khulna']))]
print(emp)