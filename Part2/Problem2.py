import pandas as pd

employees = pd.read_csv('employees.csv')
print(employees)

emp = employees.loc[(employees.experience_years >= 4), ['name', 'department']]  ## .loc[ condition , [column list] ]

print(emp)
