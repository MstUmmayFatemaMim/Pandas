import pandas as pd

employees = pd.read_csv('employees.csv')
print(employees)

emp_count=employees.department.value_counts()
print(emp_count)
city_count=employees.city.value_counts()
print(city_count)