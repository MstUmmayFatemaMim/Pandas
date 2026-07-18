import pandas as pd

patient = pd.read_csv('patients.csv')


def label(x):
    if x.Age > 50 and x.Stay_Days > 5:
        return 'High Priority'
    elif x.Age > 50:
        return 'Medium Priority'
    else:
        return 'Normal'


# patient['Priority'] = patient[['Age','Stay_Days']].apply(label, axis=1)
patient['Priority'] = patient.apply(label, axis=1)
print(patient)
