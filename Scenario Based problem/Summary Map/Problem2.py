import pandas as pd

patient = pd.read_csv('patients.csv')

patient_id = patient.describe()
print(patient_id)
