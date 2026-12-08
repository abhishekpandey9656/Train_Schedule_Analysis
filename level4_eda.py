import pandas as pd

# Load journey duration dataset
df = pd.read_csv("train_journey_duration.csv")

# Convert journey duration into hours
df["Journey_Duration_Hours"] = pd.to_timedelta(
    df["Journey_Duration"]
).dt.total_seconds() / 3600

# Calculate duration statistics
print("\nJourney Duration Analysis")

print("Average Journey Duration:",
      round(df["Journey_Duration_Hours"].mean(), 2), "hours")

print("Minimum Journey Duration:",
      round(df["Journey_Duration_Hours"].min(), 2), "hours")

print("Maximum Journey Duration:",
      round(df["Journey_Duration_Hours"].max(), 2), "hours")

print("Median Journey Duration:",
      round(df["Journey_Duration_Hours"].median(), 2), "hours")

# Find top 10 longest journeys
longest_journeys = df.sort_values(
    by="Journey_Duration_Hours",
    ascending=False
).head(10)

print("\nTop 10 Longest Train Journeys:")
print(longest_journeys[[
    "Train_No",
    "Starting_Station",
    "Ending_Station",
    "Journey_Duration_Hours"
]])

# Save analysis
df.to_csv("journey_duration_analysis.csv", index=False)

print("\nJourney duration analysis saved successfully!")


# Task 4.2: Identify High-Traffic Stations

# Load verified dataset
station_df = pd.read_csv("verified_train_schedule.csv")

# Count unique trains at each station
station_traffic = station_df.groupby(
    ["Station_Code", "Station_Name"]
)["Train_No"].nunique().reset_index(name="Total_Trains")

# Sort by train frequency
station_traffic = station_traffic.sort_values(
    by="Total_Trains",
    ascending=False
)

# Display top 10 busiest stations
print("\nTop 10 High-Traffic Stations:")
print(station_traffic.head(10))

# Save complete results
station_traffic.to_csv(
    "high_traffic_stations.csv",
    index=False
)

print("\nHigh-traffic station analysis saved successfully!")


# Task 4.3: Data Visualization

import matplotlib.pyplot as plt

# Select top 10 stations
top_10 = station_traffic.head(10)

# Create bar chart
plt.figure(figsize=(12, 6))

plt.bar(
    top_10["Station_Name"],
    top_10["Total_Trains"]
)

plt.title("Top 10 Busiest Railway Stations")
plt.xlabel("Station Name")
plt.ylabel("Number of Unique Trains")

plt.xticks(rotation=45)
plt.tight_layout()

# Save chart
plt.savefig("top_10_busiest_stations.png")

# Display chart
plt.show()

print("\nBar chart saved successfully!")


# Task 4.4: Key Observations and Insights

print("\nKEY OBSERVATIONS AND INSIGHTS")

print("1. CSMT Mumbai is the busiest station with 1027 unique trains.")
print("2. Kalyan Junction is the second busiest station with 828 unique trains.")
print("3. Thane is the third busiest station with 796 unique trains.")
print("4. The average journey duration is approximately 4.6 hours.")
print("5. The median journey duration is approximately 2.2 hours.")

print("\nLevel 4 EDA completed successfully!")

