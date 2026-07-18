import pandas as pd
patients = pd.read_csv('patients.csv')
#####   Q1
print(patients[['Age','Bill']].dtypes)

####   Q2
patients['Age']=patients['Age'].fillna(0)
print(patients['Age'])
patients['Age']=patients['Age'].astype(int)
print(patients['Age'])

######  Q3
patients['Bill']=patients['Bill'].fillna(0)
patients['Bill']=patients['Bill'].astype(int)
print(patients['Bill'])

######  Q4
print(patients[['Age','Bill']].dtypes)