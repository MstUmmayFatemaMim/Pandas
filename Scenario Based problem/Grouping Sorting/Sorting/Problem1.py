import pandas as pd

patient = pd.read_csv('patients.csv')
sort_patient = patient.sort_values('Bill', ascending=False)
print(sort_patient)
