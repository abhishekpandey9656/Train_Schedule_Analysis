import pandas as pd

# Load verified dataset
df = pd.read_csv("verified_train_schedule.csv")

# Load route classification data
routes = pd.read_csv("classified_train_routes.csv")

# Merge station data with route categories
merged_df = df.merge(
    routes[["Train_No", "Route_Number", "Route_Category"]],
    on=["Train_No", "Route_Number"],
    how="left"
)

# Task 5.1: Pivot Table
pivot_table = pd.pivot_table(
    merged_df,
    index="Station_Name",
    columns="Route_Category",
    values="Train_No",
    aggfunc="nunique",
    fill_value=0
)

print("\nStation-wise Train Distribution by Route Category:")
print(pivot_table.head(10))

# Save complete pivot table
pivot_table.to_csv("station_route_category_pivot.csv")

print("\nPivot table saved successfully!")

# Task 5.2: Cross Tabulation

cross_tab = pd.crosstab(
    routes["Route_Category"],
    routes["Route_Number"]
)

print("\nRoute Category vs Route Number:")
print(cross_tab)

# Save cross-tabulation
cross_tab.to_csv("route_category_crosstab.csv")

print("\nCross-tabulation saved successfully!")


# Task 5.3: Advanced Visualization

import matplotlib.pyplot as plt

category_counts = routes["Route_Category"].value_counts()

plt.figure(figsize=(9, 5))

plt.bar(
    category_counts.index,
    category_counts.values
)

plt.title("Distribution of Train Routes by Category")
plt.xlabel("Route Category")
plt.ylabel("Number of Routes")

plt.tight_layout()

plt.savefig("route_category_distribution.png")
plt.show()

print("\nRoute category chart saved successfully!")



# Task 5.4: Advanced Insights

print("\nADVANCED DATA INSIGHTS")

total_routes = len(routes)

for category in ["Short", "Medium", "Long"]:
    count = (routes["Route_Category"] == category).sum()
    percentage = (count / total_routes) * 100

    print(
        f"{category} Routes: {count} "
        f"({percentage:.2f}%)"
    )

print("\nTotal Routes:", total_routes)

print("\nLevel 5 Advanced Analysis completed successfully!")