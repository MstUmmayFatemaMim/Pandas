import pandas as pd

patient=pd.read_csv('patients.csv')

bill=patient.groupby(['Department'])['Bill'].agg(['sum','mean','max'])
print(bill)
