import pandas as pd

# Load standardized dataset
df = pd.read_csv("standardized_train_schedule.csv")

# Check missing values
missing_values = df.isnull().sum()

print("\nMissing Values Analysis:")
print(missing_values)

# Calculate total missing values
total_missing = missing_values.sum()

print("\nTotal Missing Values:", total_missing)

# Check missing schedule records
schedule_missing = df[
    df["Arrival_time"].isnull() |
    df["Departure_Time"].isnull()
]

print("\nRecords with Missing Schedule:")
print("Total Records:", len(schedule_missing))

# Save missing records for inspection
schedule_missing.to_csv(
    "missing_schedule_records.csv",
    index=False
)

print("\nMissing values analysis completed!")


# Task 3.2: Check Duplicate Records

# Count complete duplicate rows
total_duplicates = df.duplicated().sum()

print("\nDuplicate Records Analysis:")
print("Total Duplicate Records:", total_duplicates)

# Extract duplicate records
duplicate_records = df[df.duplicated(keep=False)]

# Save duplicate records
duplicate_records.to_csv(
    "duplicate_records.csv",
    index=False
)

print("\nDuplicate records analysis completed!")



# Task 3.3: Station Sequence Validation

# Sort records by train and route
sorted_df = df.sort_values(
    by=["Train_No", "Route_Number", "Distance"]
)

# Check whether distance decreases within a route
sorted_df["Previous_Distance"] = sorted_df.groupby(
    ["Train_No", "Route_Number"]
)["Distance"].shift(1)

# Find records where distance decreases
sequence_errors = sorted_df[
    sorted_df["Distance"] < sorted_df["Previous_Distance"]
]

print("\nStation Sequence Validation:")
print("Total Sequence Errors:", len(sequence_errors))

# Save error records
sequence_errors.to_csv(
    "station_sequence_errors.csv",
    index=False
)

print("\nStation sequence validation completed!")

# Task 3.4: Save Verified Dataset

# Remove temporary validation column
verified_df = sorted_df.drop(
    columns=["Previous_Distance"]
)

# Save verified dataset
verified_df.to_csv(
    "verified_train_schedule.csv",
    index=False
)

print("\nData Quality Validation Summary:")
print("Total Records:", len(verified_df))
print("Total Columns:", len(verified_df.columns))
print("Missing Values:", verified_df.isnull().sum().sum())
print("Duplicate Records:", verified_df.duplicated().sum())

print("\nVerified dataset saved successfully!")