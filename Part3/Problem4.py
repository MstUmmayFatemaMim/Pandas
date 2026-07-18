import pandas as pd

employees = pd.read_csv('employees.csv')
print(employees)

def checker(row):
    return row.salary>5000 and row.experience_years>=4

employees['high_performer']=employees.apply(checker,axis=1) #### axis=1 means column and axis=0 means row
print(employees)