import pandas as pd

employees = pd.read_csv('employees.csv')
print(employees)

employees['is_dhaka'] = employees['city'].map(lambda c: 'Yes' if c == 'Dhaka' else 'No')
print(employees)
