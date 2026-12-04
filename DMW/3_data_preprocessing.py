# Step 1: Import Required Libraries
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import MinMaxScaler
from sklearn.preprocessing import StandardScaler

# Step 2: Create Sample Dataset
data = {
    'Age': [22, 25, np.nan, 28, 30, 25, 35],
    'Department': ['IT', 'HR', 'IT', 'Sales', 'HR', 'HR', None],
    'Salary': [30000, 35000, 40000, np.nan, 50000, 35000, 60000],
    'Gender': ['Male', 'Female', 'Male', 'Female',
               'Male', 'Female', 'Female']
}
df = pd.DataFrame(data)
print("Original Dataset:")
print(df)

# Step 3: Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 4: Handle Missing Numerical Values
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Salary'] = df['Salary'].fillna(
    df['Salary'].mean()
)

# Step 5: Handle Missing Categorical Values
df['Department'] = df['Department'].fillna(
    df['Department'].mode()[0]
)
print("\nDataset After Handling Missing Values:")
print(df)

# Step 6: Remove Duplicate Records
df = df.drop_duplicates()
print("\nDataset After Removing Duplicates:")
print(df)

# Step 7: Encode Categorical Data
le = LabelEncoder()
df['Department_Encoded'] = le.fit_transform(
    df['Department']
)
df['Gender_Encoded'] = le.fit_transform(
    df['Gender']
)
print("\nDataset After Label Encoding:")
print(df)

# Step 8: Min-Max Normalization
minmax = MinMaxScaler()
df[['Age_Normalized', 'Salary_Normalized']] = (
    minmax.fit_transform(df[['Age', 'Salary']])
)
print("\nDataset After Normalization:")
print(df)

# Step 9: Standardization
scaler = StandardScaler()
df[['Age_Standardized', 'Salary_Standardized']] = (
    scaler.fit_transform(df[['Age', 'Salary']])
)
print("\nFinal Preprocessed Dataset:")
print(df)

# Step 10: Display Dataset Information
print("\nFinal Dataset Information:")
print(df.info())
print("\nRemaining Missing Values:")
print(df.isnull().sum())