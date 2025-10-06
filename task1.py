# Important Python Libraries 
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder

# data load
def extract_data(file_path):
    data = pd.read_csv(file_path)
    print("Data extracted successfully!")
    data=transform_data(data)
    return data
# data null value fill and transform data
def transform_data(data):
    categorical_cols = data.select_dtypes(include=["object"]).columns
    numerical_cols = data.select_dtypes(include=["int64", "float64"]).columns
    lb=LabelEncoder()
    st=StandardScaler()
    for column in categorical_cols:
        data[column]=data[column].fillna(data[column].mode()[0])
        data[column]=lb.fit_transform(data[column])
    for col in numerical_cols:
        data[col]=data[col].fillna(data[col].mean())
    data[col]=st.fit_transform(data[[col]])
    return data
# function call
dataset=extract_data(r"C:\Users\monar\OneDrive\Desktop\Interns Project\Elite Tech DS\data_science_job.csv")
print(dataset)