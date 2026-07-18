import pandas as pd

patient = pd.read_csv('patients.csv')


def label(p):
    if p.Bill > 11000:
        return 'High'
    elif 7000 <= p.Bill < 11000:
        return 'Medium'
    else:
        return 'Low'


patient['Bill_Level'] = patient.apply(label, axis=1)
print(patient)
