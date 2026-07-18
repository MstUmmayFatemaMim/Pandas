import pandas as pd

employees = pd.read_csv('employees.csv')
emp_name=employees['name'].map(lambda x: str(x) + "." * (8 - len(str(x))))
print(emp_name)
# emp_name = employees['name']
# for name in emp_name:
#     dots = "." * (8 - len(str(name)))
#     print(name + dots)