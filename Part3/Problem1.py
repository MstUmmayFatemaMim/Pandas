import pandas as pd

employees = pd.read_csv('employees.csv')
# print(employees)
emp = employees.salary.describe()
print(emp)

mean_value = employees.salary.mean()
print(f"Mean Value : ", mean_value)
median_value = employees.salary.median()
print(f"Median Value : ", median_value)
max_value = employees.salary.max()
print(f"Max Value : ", max_value)
