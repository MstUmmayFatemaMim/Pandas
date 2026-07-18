import pandas as pd

employees = pd.read_csv('employees.csv')
# print(employees)

mean_salary=employees.salary.mean()
# print(mean_salary)

employees['salary']=employees.salary.map(lambda sal: sal-mean_salary)
print(employees)

# employees['salary']=employees.salary-mean_salary
# print(employees)