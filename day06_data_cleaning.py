
import pandas as pd

# Creating Dirty Dataset

data = {
    "Name": ["Sai", "rahul", "PRIYA", "Amit", "Sai", None, "Neha", "Kiran"],
    "Age": ["23", "22", "21", "twenty", "23", "24", None, "25"],
    "City": ["Latur", "pune", "PUNE", "Mumbai", "Latur", "Delhi", None, "mumbai"],
    "Marks": [85, 90, None, 75, 85, 110, 88, -5]
}

df = pd.DataFrame(data)

# Save Before Cleaning Dataset
df.to_csv("before_cleaning.csv", index=False)

print("BEFORE CLEANING DATA")
print(df)

# Step 1: Identify Missing Values

print("\nMISSING VALUES")
print(df.isnull().sum())

# Step 2: Count Duplicate Records

print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Step 3: Fix Data Types

df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

print("\nDATA TYPES AFTER CONVERSION")
print(df.dtypes)

# Step 4: Standardize Text

df["Name"] = df["Name"].str.title()
df["City"] = df["City"].str.title()

print("\nSTANDARDIZED TEXT")
print(df[["Name", "City"]])

# Step 5: Remove Duplicate Records

df = df.drop_duplicates()

print("\nDATA AFTER REMOVING DUPLICATES")
print(df)

print("\nTotal Records After Removing Duplicates:", len(df))

# Step 6: Handle Missing Values

df["Name"] = df["Name"].fillna("Unknown")
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["City"] = df["City"].fillna("Unknown")
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

print("\nDATA AFTER HANDLING MISSING VALUES")
print(df)

print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

# Step 7: Identify Abnormal Values

print("\nABNORMAL VALUES")

abnormal_values = df[(df["Marks"] < 0) | (df["Marks"] > 100)]

print(abnormal_values)

# Step 8: Handle Abnormal Values

df.loc[(df["Marks"] < 0) | (df["Marks"] > 100), "Marks"] = df["Marks"][
    (df["Marks"] >= 0) & (df["Marks"] <= 100)
].mean()

print("\nDATA AFTER HANDLING ABNORMAL VALUES")
print(df)

# Step 9: Save After Cleaning Dataset

df.to_csv("after_cleaning.csv", index=False)

print("\nFINAL CLEANED DATASET")
print(df)

print("\nAfter cleaning dataset saved successfully!")
