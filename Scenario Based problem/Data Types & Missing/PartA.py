import pandas as pd

patients = pd.read_csv('patients.csv')
###### Q1
first_rows =patients.head(5)
print(first_rows)
###### Q2
last_rows = patients.tail(3)
print(last_rows)

######  Q3 --> Row and Column Numbers
### Number of rows
print(len(patients))
### Number of rows and column
print(patients.shape)
### Number of column
print(len(patients.columns))

######  Q4 --> Column Name
print(patients.columns)

######  Q5 --> Column types
print(patients.dtypes)


######  Q6 --> Dataset Info
print(patients.info())
