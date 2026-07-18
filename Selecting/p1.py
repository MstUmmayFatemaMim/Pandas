import pandas as pd

employees=pd.read_csv('employees.csv')

# emp=employees.iloc[:4,[2,3]]
# print(emp)

emp=employees.loc[:4,['name','department']]
print(emp)