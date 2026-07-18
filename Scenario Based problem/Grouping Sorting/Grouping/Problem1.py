import pandas as pd

patient = pd.DataFrame({
    "Patient_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112],
    "Patient_Name": ["Mim", "John", "Alice", "David", "Sara", "Tom", "Nina", "Alex", "Eva", "Ryan", "Sophia", "Chris"],
    "Department": ["Cardiology", "Neurology", "Cardiology", "Orthopedics", "Neurology",
                   "Cardiology", "Orthopedics", "Neurology", "Cardiology",
                   "Orthopedics", "Cardiology", "Neurology"],
    "Doctor": ["Dr. A", "Dr. B", "Dr. A", "Dr. C", "Dr. B",
               "Dr. A", "Dr. C", "Dr. B", "Dr. A",
               "Dr. C", "Dr. D", "Dr. D"],
    "Gender": ["Female", "Male", "Female", "Male", "Female",
               "Male", "Female", "Male", "Female", "Male", "Female", "Male"],
    "Age": [24, 45, 30, 60, 38, 50, 27, 41, 33, 55, 29, 47],
    "Bill": [5000, 12000, 7000, 15000, 9000, 11000, 8000, 10000, 6000, 14000, 13000, 9000],
    "Stay_Days": [2, 5, 3, 7, 4, 5, 3, 4, 2, 6, 5, 4],
    "Insurance": ["Yes", "No", "Yes", "No", "Yes", "Yes", "No", "Yes", "No", "Yes", "No", "Yes"]
})

patient.to_csv('patients.csv', index=False)
patient = pd.read_csv('patients.csv')
revenue = patient.groupby('Department')['Bill'].sum()
print(revenue)
