import pandas as pd

employees = pd.read_csv('employees.csv')
print(employees)
employees['performance_score'] = (employees['salary'] / 1000) + (employees['experience_years'] * 2)
print(employees)
