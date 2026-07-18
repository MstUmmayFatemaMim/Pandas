import pandas as pd
patients = pd.read_csv('patients.csv')

# #####   Which columns contain missing values?
# print(patients.isnull().any())
#
# ###### How many missing values are there in each column?
# print(patients.isnull().sum())

####    Display only the patients whose Age is missing.
# print(patients['Age'].isnull())   #####-->Display all values where is null and where is not null
print(patients[patients['Age'].isna()])     ### -->Display the specific values where is null

print(patients[patients['Department'].isna()])

print(patients[patients['Bill'].notnull()]['Bill'])
# print(patients.loc[patients['Bill'].notnull(),'Bill'])