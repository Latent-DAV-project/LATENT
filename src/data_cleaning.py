
import pandas as pd
import numpy as np

# Load the dataset
file_path = "FD001_organized.xlsx.xlsx"
df = pd.read_excel(file_path)

# Display the first five rows
print(df.head())

# Check dataset dimensions
print("Dataset shape:", df.shape)

# Check column information and data types
df.info()

# Count missing values
missing_counts = df.isna().sum()
print(missing_counts)
print("Total Missing Values:", missing_counts.sum())

# Check duplicate rows
duplicate_count = df.duplicated().sum()
print("Duplicate Rows:", duplicate_count)

# Check duplicate engine-cycle records
duplicate_cycles = df.duplicated(
    subset=["unit_number", "time_cycles"]
).sum()
print("Duplicate Engine-Cycle Records:", duplicate_cycles)

# Check column names and data types
print("Column names:", df.columns.tolist())
print("\nData types:")
print(df.dtypes)

# Check non-numeric columns
print("\nNon-numeric columns:",
      df.select_dtypes(exclude=[np.number]).columns.tolist())

# Detect outliers in sensor columns using IQR
sensor_columns = [col for col in df.columns if col.startswith("sensor_")]
outlier_counts = {}

for sensor in sensor_columns:
    Q1 = df[sensor].quantile(0.25)
    Q3 = df[sensor].quantile(0.75)
    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[
        (df[sensor] < lower_bound) | (df[sensor] > upper_bound)
    ]
    outlier_counts[sensor] = len(outliers)

outlier_results = pd.DataFrame(
    list(outlier_counts.items()),
    columns=["Sensor", "Outlier Count"]
)
display(outlier_results)

print("Sensors with outliers:",
      sum(count > 0 for count in outlier_counts.values()))
print("Sensors without outliers:",
      sum(count == 0 for count in outlier_counts.values()))

# Identify constant columns
constant_columns = df.columns[df.nunique() == 1].tolist()
print("Constant columns:", constant_columns)

# Create a cleaned copy and remove constant columns
df_cleaned = df.copy()
df_cleaned = df_cleaned.drop(columns=constant_columns)

print("Original shape:", df.shape)
print("Cleaned shape:", df_cleaned.shape)

# Verify the cleaned dataset 
print("Cleaned Dataset Shape:", df_cleaned.shape)

print("Missing Values:", df_cleaned.isna().sum().sum())
print("Duplicate Rows:", df_cleaned.duplicated().sum())
print("Constant Columns:",
      df_cleaned.columns[df_cleaned.nunique() == 1].tolist())

# Before and after cleaning comparison
print("Before Cleaning:", df.shape)
print("After Cleaning:", df_cleaned.shape)

print("\nMissing Values Before:", df.isna().sum().sum())
print("Missing Values After:", df_cleaned.isna().sum().sum())

print("\nDuplicates Before:", df.duplicated().sum())
print("Duplicates After:", df_cleaned.duplicated().sum())

print("\nConstant Columns Before:", (df.nunique() == 1).sum())
print("Constant Columns After:", (df_cleaned.nunique() == 1).sum())

# Document cleaning decisions
print("Missing Values: No action needed")
print("Duplicates: No action needed")
print("Structural Errors: None")
print("Outliers: Retained")
print("Constant Columns: 7 columns removed")

print("\nFinal Shape:", df_cleaned.shape)

# Save the cleaned dataset
df_cleaned.to_excel("FD001_cleaned.xlsx", index=False)
print("Cleaned dataset saved successfully.")
