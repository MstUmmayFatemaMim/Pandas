import pandas as pd

employees=pd.DataFrame({'name':['mim','raju','ranju','rahim','karim','saima','samiya'],'department':['CSE','EEE','CSE','BBA','CSE','BBA','EEE'],'joining_year':['2024','2026','2025','2025','2026','2025','2024']},index=[101,102,103,104,105,106,107])
employees.index.name='emp_id'
print(employees)
employees.to_csv('employees.csv')
