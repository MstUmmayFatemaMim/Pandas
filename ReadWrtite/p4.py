import pandas as pd
employees=pd.read_csv('employees.csv',index_col='emp_id')
print(employees.head())
print(employees.shape)