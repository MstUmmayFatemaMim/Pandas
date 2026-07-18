import pandas as pd

patient = pd.read_csv('patients.csv')

###### Q1
average_age = patient['Age'].mean()
patient['Age'] = patient['Age'].fillna(average_age)
print(patient['Age'])


####### Q2
patient['Bill']=patient['Bill'].fillna(0)
print(patient['Bill'])

####### Q3
patient['Department']=patient['Department'].fillna('General')
print(patient['Department'])

####### Q4
median_days=patient['Stay_Days'].median()
print(median_days)
patient['Stay_Days']=patient['Stay_Days'].fillna(median_days)
print(patient['Stay_Days'])

####### Q5
patient['Insurance']=patient['Insurance'].replace('Unknown','No')
print(patient['Insurance'])
patient['Insurance']=patient['Insurance'].fillna('No')
print(patient['Insurance'])

####### Q6
print(patient.isnull().sum())
####### Q1
