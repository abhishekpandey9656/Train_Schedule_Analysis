import pandas as pd

# Load verified train schedule
df = pd.read_csv("verified_train_schedule.csv")

print("Train Enquiry System")
print("--------------------")

print("Total Records:", len(df))
print("Total Trains:", df["Train_No"].nunique())
print("Total Stations:", df["Station_Code"].nunique())

print("\nDataset loaded successfully!")


# Step 3: User Input

print("\nEnter Journey Details")

source = input("Enter Starting Station: ").strip().upper()

destination = input("Enter Destination Station: ").strip().upper()

print("\nJourney Details:")
print("Source:", source)
print("Destination:", destination)

# Step 5: Select Exact Stations

source_options = df[
    df["Station_Name"].str.contains(
        source, case=False, na=False
    )
][["Station_Code", "Station_Name"]].drop_duplicates().reset_index(drop=True)

destination_options = df[
    df["Station_Name"].str.contains(
        destination, case=False, na=False
    )
][["Station_Code", "Station_Name"]].drop_duplicates().reset_index(drop=True)


print("\nSelect Source Station:")
for i, row in source_options.iterrows():
    print(f"{i+1}. {row['Station_Name']} ({row['Station_Code']})")

source_choice = int(input("Enter Source Station Number: "))
selected_source = source_options.iloc[source_choice - 1]


print("\nSelect Destination Station:")
for i, row in destination_options.iterrows():
    print(f"{i+1}. {row['Station_Name']} ({row['Station_Code']})")

destination_choice = int(input("Enter Destination Station Number: "))
selected_destination = destination_options.iloc[destination_choice - 1]


print("\nSelected Journey:")
print("Source:", selected_source["Station_Name"])
print("Destination:", selected_destination["Station_Name"])


# Step 6: Search Direct Trains

sorted_df = df.sort_values(
    by=["Train_No", "Route_Number", "Distance"]
)

direct_trains = []

for (train_no, route_no), group in sorted_df.groupby(
    ["Train_No", "Route_Number"]
):
    group = group.reset_index(drop=True)

    source_rows = group[
        group["Station_Code"] == selected_source["Station_Code"]
    ]

    destination_rows = group[
        group["Station_Code"] == selected_destination["Station_Code"]
    ]

    if source_rows.empty or destination_rows.empty:
        continue

    source_index = source_rows.index[0]
    destination_index = destination_rows.index[0]

    if source_index < destination_index:

        source_row = group.iloc[source_index]
        destination_row = group.iloc[destination_index]

        departure = pd.to_timedelta(source_row["Departure_Time"])
        arrival = pd.to_timedelta(destination_row["Arrival_time"])

        duration = arrival - departure

        if duration < pd.Timedelta(0):
            duration += pd.Timedelta(days=1)

        direct_trains.append({
            "Train_No": train_no,
            "Route_Number": route_no,
            "Departure_Time": source_row["Departure_Time"],
            "Arrival_Time": destination_row["Arrival_time"],
            "Journey_Duration": str(duration)
        })


# Display Results

print("\nDIRECT TRAINS AVAILABLE")

if direct_trains:

    train_results = pd.DataFrame(direct_trains)

    print("Total Direct Trains:", len(train_results))

    print(train_results.to_string(index=False))

    train_results.to_csv(
        "direct_train_results.csv",
        index=False
    )

    print("\nTrain results saved successfully!")

else:
    print("No direct trains found between these stations.")