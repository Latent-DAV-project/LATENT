
import pandas as pd

# Load the original text file and separate values into columns
file_path = "data/train_FD001.txt"
raw_df = pd.read_csv(file_path, sep=r"\s+", header=None)

# Assign column names
column_names = (
    ["unit_number", "time_cycles"]
    + [f"op_setting_{i}" for i in range(1, 4)]
    + [f"sensor_{i}" for i in range(1, 22)]
)

raw_df.columns = column_names

print("Original text file converted into columns.")
print("Number of columns:", raw_df.shape[1])


# Load the organized Excel dataset
df = pd.read_excel("data/FD001_organized.xlsx")

print("\nOrganized dataset:")
print(df.head())


# Check basic dataset information
def check_data(df):
    print("\nDataset shape:", df.shape)
    print("Number of engines:", df["unit_number"].nunique())
    print("Missing values:", df.isna().sum().sum())
    df.info()


check_data(df)


# Generate descriptive statistics
print("\nDescriptive statistics:")
print(df.describe().T)


# Identify constant columns
unique_counts = df.nunique()
constant_columns = unique_counts[unique_counts == 1]

print("\nConstant columns:")
print(constant_columns)


# Check operating cycles for each engine
engine_cycles = df.groupby("unit_number")["time_cycles"].max()

print("\nMinimum engine cycles:", engine_cycles.min())
print("Maximum engine cycles:", engine_cycles.max())
print("Average engine cycles:", engine_cycles.mean())


# Check engine starting cycles
start_cycles = df.groupby("unit_number")["time_cycles"].min()

print("\nEngines starting at cycle 1:", (start_cycles == 1).sum())
print("Total engines:", len(start_cycles))


# Compare the original and organized datasets
print("\nOriginal shape:", raw_df.shape)
print("Organized shape:", df.shape)

# Compare column names and data values
print("Same columns:", raw_df.columns.equals(df.columns))

if raw_df.shape == df.shape and raw_df.columns.equals(df.columns):
    # Compare values without requiring identical data types
    import numpy as np

    print(
        "Data matches:",
        np.allclose(
            raw_df.to_numpy(dtype=float),
            df.to_numpy(dtype=float),
            rtol=0,
            atol=1e-8
        )
    )
else:
    print("Data matches: False")
