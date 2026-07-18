import pandas as pd

patient = pd.read_csv('patients.csv')
sort_patient = patient.sort_values(by=['Department', 'Bill'], ascending=[True, False])
print(sort_patient)
