import pandas as pd

patient = pd.read_csv('patients.csv')
sorted_patient = patient.groupby('Department')['Bill'].sum().sort_values(ascending=False)
print(sorted_patient)
