import pandas as pd
patient=pd.read_csv('patients.csv')
revenue=patient.groupby(['Department','Doctor'])['Bill'].sum()
print(revenue)
print(type(revenue))