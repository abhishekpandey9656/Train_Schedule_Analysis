import pandas as pd

# Load original dataset
df = pd.read_csv("Dataset1.csv")

# Standardize time columns
df["Arrival_time"] = pd.to_datetime(
    df["Arrival_time"], format="%H:%M:%S", errors="coerce"
).dt.strftime("%H:%M:%S")

df["Departure_Time"] = pd.to_datetime(
    df["Departure_Time"], format="%H:%M:%S", errors="coerce"
).dt.strftime("%H:%M:%S")

# Check standardized values
print("Arrival Time Sample:")
print(df["Arrival_time"].head())

print("\nDeparture Time Sample:")
print(df["Departure_Time"].head())

# Save processed dataset
df.to_csv("standardized_train_schedule.csv", index=False)

print("\nStandardized dataset saved successfully!")



# Task 2.2: Calculate Journey Duration

# Sort train records by route and distance
sorted_df = df.sort_values(
    by=["Train_No", "Route_Number", "Distance"]
)

# Get first and last station of every route
routes = sorted_df.groupby(["Train_No", "Route_Number"])

journey = routes.agg(
    Starting_Station=("Station_Name", "first"),
    Ending_Station=("Station_Name", "last"),
    Departure_Time=("Departure_Time", "first"),
    Arrival_Time=("Arrival_time", "last")
).reset_index()

# Convert time into datetime
departure = pd.to_timedelta(journey["Departure_Time"])
arrival = pd.to_timedelta(journey["Arrival_Time"])

# Calculate journey duration
journey["Journey_Duration"] = arrival - departure

# Adjust negative durations for midnight crossing
journey.loc[
    journey["Journey_Duration"] < pd.Timedelta(0),
    "Journey_Duration"
] += pd.Timedelta(days=1)

# Save results
journey.to_csv("train_journey_duration.csv", index=False)

print("\nJourney Duration Analysis Completed!")
print("Total Routes:", len(journey))
print("\nJourney Duration Sample:")
print(journey[[
    "Train_No", "Starting_Station", "Ending_Station",
    "Journey_Duration"
]].head())

print("\nFile saved: train_journey_duration.csv")


# Task 2.3: Analyze Route Distance

print("\nRoute Distance Analysis")

print("Minimum Distance:", df["Distance"].min())
print("Maximum Distance:", df["Distance"].max())
print("Average Distance:", df["Distance"].mean())
print("Median Distance:", df["Distance"].median())

print("\nDistance Distribution:")
print(df["Distance"].describe())


# Task 2.3: Calculate Total Route Distance

sorted_df = df.sort_values(
    by=["Train_No", "Route_Number", "Distance"]
)

route_distance = sorted_df.groupby(
    ["Train_No", "Route_Number"]
).agg(
    Starting_Station=("Station_Name", "first"),
    Ending_Station=("Station_Name", "last"),
    Total_Distance=("Distance", "max")
).reset_index()

print("\nRoute Distance Summary:")
print("Total Routes:", len(route_distance))
print("Minimum Route Distance:", route_distance["Total_Distance"].min())
print("Maximum Route Distance:", route_distance["Total_Distance"].max())

route_distance.to_csv("train_route_distance.csv", index=False)

print("\nRoute distance file saved successfully!")


# Task 2.3: Analyze Total Route Distance

print("\nTotal Route Distance Distribution:")
print(route_distance["Total_Distance"].describe())

print("\nDistance Quartiles:")
print(route_distance["Total_Distance"].quantile([0.25, 0.50, 0.75]))



# Task 2.3: Classify Routes

def classify_route(distance):
    if distance <= 100:
        return "Short"
    elif distance <= 500:
        return "Medium"
    else:
        return "Long"


route_distance["Route_Category"] = route_distance[
    "Total_Distance"
].apply(classify_route)

# Count routes in each category
category_count = route_distance["Route_Category"].value_counts()

print("\nRoute Classification Summary:")
print(category_count)

# Save classified routes
route_distance.to_csv(
    "classified_train_routes.csv",
    index=False
)

print("\nClassified route data saved successfully!")


# Task 2.4: Station-wise Train Frequency

station_frequency = df.groupby(
    ["Station_Code", "Station_Name"]
)["Train_No"].nunique().reset_index(name="Total_Trains")

# Sort stations by train frequency
station_frequency = station_frequency.sort_values(
    by="Total_Trains",
    ascending=False
)

print("\nTop 10 Stations by Train Frequency:")
print(station_frequency.head(10))

# Save complete station frequency data
station_frequency.to_csv(
    "station_train_frequency.csv",
    index=False
)

print("\nStation-wise train frequency saved successfully!")