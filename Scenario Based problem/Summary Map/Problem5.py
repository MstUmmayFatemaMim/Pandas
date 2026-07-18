import pandas as pd

patient = pd.read_csv('patients.csv')
patient['Estimated_Bill'] = patient['Bill'] / 10
print(patient)
