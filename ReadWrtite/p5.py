import pandas as pd
employees=pd.read_csv('employees.csv',index_col='emp_id')
employees['bonus_eligible']='400'
employees.to_csv('updated_employees.csv')