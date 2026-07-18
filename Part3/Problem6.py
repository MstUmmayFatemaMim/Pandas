import pandas as pd

employees = pd.read_csv('employees.csv')
# print(employees)

mean_salary=employees.salary.mean()
print(mean_salary)
employees['salary']=employees['salary'].fillna(mean_salary)
print(employees)
employees['salary_filled']=employees['salary']
print(employees)
employees['tax']=employees.salary.map(lambda sal: ((sal*10)/100))
print(employees)