import pandas as pd

patient = pd.read_csv('patients.csv')
bill = pd.read_csv('bills.csv')
print(patient)
print(bill)

patient = patient.rename(columns={'Name': 'Patient_Name'})
print(f"Rename the name column\n {patient}")
bill = bill.rename(columns={'Bill': 'Hospital_Bill'})
print(f"Rename the bill column\n {bill}")
patient = patient.rename(index={0: 'Patient A', 1: 'Patient B', 2: 'Patient C', 3: 'Patient D'})
print(f"Index Name:\n{patient}")
patient = patient.index.rename("Patient_Record")
print(f"Index Naming:\n{patient}")
# index_name=patient.index.name = "Patient_Record"
# print(f"Index Naming:{index_name}")
print(patient)
