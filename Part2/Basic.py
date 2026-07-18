import pandas as pd

data = {
    'emp_id': [101, 102, 103, 104, 105, 106, 107, 108],
    'name': ['Rahim', 'Karim', 'Salma', 'Tania', 'Jahid', 'Nadia', 'Sohel', 'Mitu'],
    'department': ['CSE', 'EEE', 'CSE', 'BBA', 'CSE', 'EEE', 'BBA', 'CSE'],
    'salary': [55000, 48000, 62000, 39000, 71000, None, 42000, 58000],
    'experience_years': [3, 2, 5, 1, 7, 4, 2, 6],
    'city': ['Dhaka', 'Chittagong', 'Dhaka', 'Sylhet', 'Dhaka', 'Khulna', 'Sylhet', 'Dhaka']
}

employees = pd.DataFrame(data)
print(employees)
# Always use index=False when saving dataframes to CSV
employees.to_csv('employees.csv', index=False)

