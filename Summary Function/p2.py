import pandas as pd
employees = pd.read_csv('employees.csv')
def label(x):
    if x.department == 'CSE' and x.salary > 55000:
        return 'Top CSE'
    elif x.department == 'CSE' and x.salary < 55000:
        return 'Regular CSE'
    else:
        return 'Non-CSE'

employees['tag']=employees.apply(label,axis=1)
print(employees)