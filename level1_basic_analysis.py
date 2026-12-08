import pandas as pd

# Load dataset
df = pd.read_csv("Dataset1.csv")

# Display first 5 rows
print("\nFirst 5 Records:")
print(df.head())

# Dataset dimensions
print("\nDataset Shape:", df.shape)

# Total records
print("Total Records:", df.shape[0])

# Total attributes
print("Total Attributes:", df.shape[1])

# Column names
print("\nColumn Names:")
print(df.columns.tolist())

# Dataset information
print("\nDataset Information:")
df.info()


# Task 1.2: Starting and Ending Stations

# Sort data according to train number and distance
sorted_df = df.sort_values(
    by=["Train_No", "Route_Number", "Distance"]
)

# Group data by train number and route number
train_routes = sorted_df.groupby(
    ["Train_No", "Route_Number"]
)

# Extract starting and ending stations
result = train_routes.agg(
    Starting_Station=("Station_Name", "first"),
    Ending_Station=("Station_Name", "last")
).reset_index()

# Display results
print("\nStarting and Ending Stations:")
print(result.head(20))

# Save results
result.to_csv("train_start_end_stations.csv", index=False)

print("\nResults saved successfully!")

# Task 1.3: Calculate Stops Per Train

stops_per_train = df.groupby("Train_No").size()

# Convert into DataFrame
stops_per_train = stops_per_train.reset_index(name="Total_Stops")

# Display first 20 trains
print("\nNumber of Stops Per Train:")
print(stops_per_train.head(20))

# Total trains
print("\nTotal Trains:", len(stops_per_train))

# Save result
stops_per_train.to_csv("stops_per_train.csv", index=False)

print("\nFile saved successfully!")

# Task 1.4: Identify trains with maximum and minimum stops

max_stops = stops_per_train["Total_Stops"].max()
min_stops = stops_per_train["Total_Stops"].min()

max_train = stops_per_train[
    stops_per_train["Total_Stops"] == max_stops
]

min_train = stops_per_train[
    stops_per_train["Total_Stops"] == min_stops
]

print("\nTrain(s) with Maximum Stops:")
print(max_train)

print("\nTrain(s) with Minimum Stops:")
print(min_train)

print("\nMaximum Stops:", max_stops)
print("Minimum Stops:", min_stops)