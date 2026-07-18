import pandas as pd

employees = pd.read_csv('employees.csv')
# print(employees)

def experience(exp):
    if exp<3:
        return 'Junior'
    elif 3 <= exp <= 5:
        return 'Mid'
    elif exp>5:
        return 'Senior'
    else:
        return 'Lesson'

emp=employees.experience_years.map(experience)
# print(emp)
employees['experience_level']=emp
print(employees)