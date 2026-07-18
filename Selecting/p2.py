import pandas as pd

employees=pd.read_csv('employees.csv')
emp=employees.loc[(employees['experience_years']>=5)]
print(emp)