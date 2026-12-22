# DAY 5 - PANDAS BASICS

import pandas as pd

# Load Dataset
df = pd.read_csv("Day05_Dataset.csv")

print("Dataset Loaded Successfully")

# Display First 10 Rows
print(df.head(10))

# Display First 10 Rows

print("\nFirst 10 Rows:")
print(df.head(10))

# Display Last 10 Rows

print("\nLast 10 Rows:")
print(df.tail(10))

# Find Number of Rows

print("\nNumber of Rows:")
print(df.shape[0])

# Find Number of Columns

print("\nNumber of Columns:")
print(df.shape[1])

# Check Data Types

print("\nData Types:")
print(df.dtypes)

# Find Missing Values

print("\nMissing Values:")
print(df.isnull().sum())

# Generate Summary Statistics

print("\nSummary Statistics:")
print(df.describe())