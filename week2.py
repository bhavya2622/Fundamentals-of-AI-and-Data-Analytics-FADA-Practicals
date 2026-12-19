import pandas as pd
import numpy as np

# 1. Load Titanic Dataset
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)

# 2. Inspect Dataset
print("First 5 Rows:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

# 3. Handle Missing Values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])
df["Cabin"] = df["Cabin"].fillna("Unknown")

# 4. Remove Duplicate Records
df.drop_duplicates(inplace=True)

# 5. Correct Data Types
df["Age"] = df["Age"].astype(float)
df["Survived"] = df["Survived"].astype(int)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# 6. Filter Data
print("\nPassengers Above 30 Years:")
print(df[df["Age"] > 30][["Name", "Age"]].head())

# 7. Sort Data
print("\nPassengers Sorted by Age:")
print(df.sort_values(by="Age", ascending=False)[["Name", "Age"]].head())

# 8. Group and Aggregate Data
print("\nAverage Age by Passenger Class:")
print(df.groupby("Pclass")["Age"].mean())

print("\nSurvival Count:")
print(df.groupby("Survived")["PassengerId"].count())

print("\nAverage Fare by Passenger Class:")
print(df.groupby("Pclass")["Fare"].mean())

# 9. NumPy Vectorised Calculation
numbers = np.array([10, 20, 30, 40, 50])

vector_result = numbers * 2

print("\nNumPy Vectorised Result:")
print(vector_result)

# 10. Equivalent Python Loop
loop_result = []

for num in numbers:
    loop_result.append(num * 2)

print("\nPython Loop Result:")
print(loop_result)

# 11. Save Cleaned Dataset
df.to_csv("cleaned_titanic.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")