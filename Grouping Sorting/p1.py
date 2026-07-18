import pandas as pd

patients = pd.DataFrame({
    "Patient_ID": [101,102,103,104,105,106,107,108,109,110],
    "Patient_Name": ["Mim","John","Alice","David","Sara","Tom","Nina","Alex","Eva","Ryan"],
    "Department": ["Cardiology","Neurology","Cardiology","Orthopedics","Neurology",
                   "Cardiology","Orthopedics","Neurology","Cardiology","Orthopedics"],
    "Age": [24,45,30,60,38,50,27,41,33,55],
    "Gender": ["Female","Male","Female","Male","Female",
               "Male","Female","Male","Female","Male"],
    "Bill": [5000,12000,7000,15000,9000,11000,8000,10000,6000,14000],
    "Stay_Days": [2,5,3,7,4,5,3,4,2,6],
    "Insurance": ["Yes","No","Yes","No","Yes","Yes","No","Yes","No","Yes"]
})

df=pd.DataFrame(patients)
df.to_csv('patients.csv',index=False)