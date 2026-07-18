import pandas as pd

patient = pd.read_csv('patients.csv')


def label(x):
    if x.Insurance == "Yes":
        return "Insured"
    else:
        return "Not Insured"


patient['Insurance_status'] = patient.apply(label, axis=1)
print(patient)
