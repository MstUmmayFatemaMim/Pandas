import pandas as pd

patients = pd.read_csv('patients.csv')
bills = pd.read_csv('bills.csv')
new_patients = pd.read_csv('new_patients.csv')
####### Q1
patients = pd.concat([patients, new_patients], ignore_index=True)
print(f"Marge patient file: \n{patients}")

####### Q2
city = pd.DataFrame({"City": ['Dhaka', 'Khulna', 'Dhaka', 'Rajshahi']})
update_city = pd.concat([patients, city], axis=1)
print(f"Marge city file: \n{update_city}")

####### Q3
merge_file = pd.merge(patients, bills)
print(merge_file)

sorted_value = merge_file.sort_values(by=['Bill'], ascending=False)
print(sorted_value)
