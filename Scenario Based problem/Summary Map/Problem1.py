import pandas as pd

patient = pd.read_csv('patients.csv')
#####   Problem 1
age_mean = patient['Age'].mean()
print(age_mean)

######  Problem 2
bill_min = patient['Bill'].min()
print(bill_min)

######  Problem 3
bill_max = patient['Bill'].max()
print(bill_max)

####    Problem 4
bill_median = patient['Bill'].median()
print(bill_median)

######  Problem 5
revenue = patient['Bill'].sum()
print(revenue)

######  Problem 6
s_deviation = patient['Bill'].std()
print(s_deviation)

######  Problem 7
frequent = patient['Department'].describe()
print(frequent['freq'])
#####   Problem 8
print(frequent['unique'])

#####   Problem 8
# unique_value=patient['Department'].unique()
# print(unique_value)

#####   Problem 9
insurance = patient['Insurance'].describe()
print(insurance['freq'])

#####   Problem 10
number_of_patients = len(patient)
print(number_of_patients)
