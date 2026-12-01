import pandas as pd
import numpy as np

#Load data
df = pd.read_csv('./employees.csv')

print("Raw Dataset: ")
print(df)

#Explore the Dataset

print("\nShape Of Dataset: ", df.shape)
print("\nDataset Info: ")
print(df.info())

print("\nMissing values in each column:")
print(df.isnull().sum())

df = df.drop_duplicates()
print("\nAfter removing duplicates, shape: ", df.shape)

#Handle Missing Values

#Replace the text 'NA' in Salary with an actual NaN, then convert to numeric
df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')

# Fill numerical columns with the median (robust to outliers)
df['Age'] = df['Age'].fillna(df['Age'].median())
df['Salary'] = df['Salary'].fillna(df['Salary'].median())

# Fill categorical columns with the mode (most frequent value) 
df['Gender'] = df['Gender'].fillna(df['Gender'].mode()[0])
df['Department'] = df['Department'].fillna(df['Department'].mode()[0])

print("\nMissing values after treatment:")
print(df.isnull().sum())

#Removing leading/trailing spaces from names
df['Name'] = df['Name'].str.strip()

#Standard Gender Values
df['Gender'] = df['Gender'].str.strip().str.upper().replace({
    'MALE': 'Male',
    'M' : 'Male',
    'FEMALE' : 'Female',
    'F' : 'Female'
})

#Standardize Department Names
df['Department'] = df['Department'].str.strip().str.upper()

print("\nDataset After Standardizing text values: ")
print(df)

#Correct Data Types
df['JoiningDate'] = pd.to_datetime(df['JoiningDate'], errors='coerce', dayfirst=False)
df['Age'] = df['Age'].astype(int)
print("\nUpdated Data Types: ")
print(df.dtypes)

Q1 = df['Age'].quantile(0.25)
Q3 = df['Age'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

print('\nLower bound:', lower_bound, ' Upper bound: ', upper_bound)

#Cap outlier values instead of dropping the record
df['Age'] = np.where(df['Age'] > upper_bound, upper_bound,
                    np.where(df['Age'] < lower_bound, lower_bound, df['Age']))

print('\nAge column after outlier treatment: ')
print(df['Age'])

#Encode categorical variables

df_encoded = pd.get_dummies(df, columns=['Gender', 'Department'], drop_first=True)
print("\nDataset after one-hot encoding: ")
print(df_encoded.head())

#Normalize numerical columns using Min-Max scaling (NumPy)

df_encoded['Salary_Normalized'] = (
    (df_encoded['Salary'] - np.min(df_encoded['Salary'])) /
    (np.max(df_encoded['Salary']) - np.min(df_encoded['Salary']))
)

print('\nFinal Cleaned and Preprocessed Dataset: ')
print(df_encoded)