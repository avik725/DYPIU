import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#Load Dataset
df = sns.load_dataset('titanic')

print('Shape of dataset:', df.shape)
print(df.head())
print(df.describe())

print('Mean Age:', df['age'].mean())
print('Median Age:', df['age'].median())
print('Mode Age:', df['age'].mode()[0])
print('Standard Deviation of Age:', df['age'].std())
print('Variance of Age:', df['age'].var())
print('Skewness of Age:', df['age'].skew())
print('Kurtosis of Age:', df['age'].kurt())
print(df['class'].value_counts(dropna=False))
print('Missing values:')
print(df.isnull().sum())

plt.figure(figsize=(8, 4))
sns.heatmap(df.isnull(), cbar=False, cmap='viridis')
plt.title('Missing Value Map')
plt.tight_layout()
plt.show()
 
 
plt.figure(figsize=(6, 4))
sns.histplot(df['age'].dropna(), kde=True, bins=20, color='steelblue')
plt.title('Distribution of Age')
plt.xlabel('Age')
plt.tight_layout()
plt.show()

plt.figure(figsize=(6, 4))
sns.countplot(x='class', data=df, hue='class', palette='Set2', legend=False)
plt.title('Passenger Count by Class')
plt.tight_layout()
plt.show()

plt.figure(figsize=(6, 4))
sns.boxplot(y=df['fare'], color='lightcoral')
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.show()

cols = ['survived', 'age', 'fare', 'sibsp', 'parch']
sns.pairplot(df[cols].dropna(), hue='survived')
plt.suptitle('Pair Plot of Numerical Features', y=1.02)
plt.show()
