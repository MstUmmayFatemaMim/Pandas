import pandas as pd
patient=pd.read_csv('patients.csv')
average_bill=patient.groupby('Doctor')['Bill'].mean()
print(average_bill)