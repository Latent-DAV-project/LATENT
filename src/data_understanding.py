
import pandas as pd

# Load the original dataset
file_path = "data/train_FD001.txt"
df = pd.read_csv(file_path, sep=r"\s+", header=None)

# Assign column names
column_names = (
    ["unit_number", "time_cycles"]
    + [f"op_setting_{i}" for i in range(1, 4)]
    + [f"sensor_{i}" for i in range(1, 22)]
)

df.columns = column_names
print(df.head())


# Check basic dataset information
def check_data(df):
    print("Dataset shape:", df.shape)
    print("Number of engines:", df["unit_number"].nunique())
    print("Missing values:", df.isna().sum().sum())
    df.info()


check_data(df)


# Generate descriptive statistics
print(df.describe().T)


# Identify constant columns
unique_counts = df.nunique()
constant_columns = unique_counts[unique_counts == 1]

print("Constant columns:")
print(constant_columns)


# Check operating cycles for each engine
engine_cycles = df.groupby("unit_number")["time_cycles"].max()

print("Minimum engine cycles:", engine_cycles.min())
print("Maximum engine cycles:", engine_cycles.max())
print("Average engine cycles:", engine_cycles.mean())


# Check engine starting cycles
start_cycles = df.groupby("unit_number")["time_cycles"].min()

print("Engines starting at cycle 1:", (start_cycles == 1).sum())
print("Total engines:", len(start_cycles))


# Save the structured dataset
df.to_csv("data/FD001_structured.csv", index=False)


# Verify the exported dataset
structured_df = pd.read_csv("data/FD001_structured.csv")

print("Original shape:", df.shape)
print("Exported shape:", structured_df.shape)
print("Data matches:", df.equals(structured_df))
