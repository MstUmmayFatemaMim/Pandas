import pandas as pd

patient = pd.read_csv('patients.csv')
sort_patient = patient.sort_values('Age')
# print(sort_patient['Age'])
print(sort_patient)
