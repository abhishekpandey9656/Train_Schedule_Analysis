import streamlit as st
import pandas as pd
from pathlib import Path

# Page Configuration
st.set_page_config(
    page_title="Train Enquiry System",
    page_icon="🚆",
    layout="wide"
)

# Load Dataset
@st.cache_data
def load_data():
    file_path = Path("verified_train_schedule.csv")
    return pd.read_csv(file_path)


# Format Journey Duration
def format_duration(duration):
    total_minutes = int(duration.total_seconds() // 60)
    hours = total_minutes // 60
    minutes = total_minutes % 60
    return f"{hours}h {minutes}m"


try:
    df = load_data()

    # Sidebar
    st.sidebar.title("🚆 Rail Enquiry")

    menu = st.sidebar.radio(
        "Navigation",
        ["Home", "Train Enquiry", "Data Analytics", "About"]
    )

    # HOME PAGE
    if menu == "Home":

        st.title("🚆 Indian Train Schedule & Enquiry System")

        st.write(
            "Explore train schedules, railway routes "
            "and station information."
        )

        st.divider()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Records", f"{len(df):,}")
        col2.metric("Total Trains", f"{df['Train_No'].nunique():,}")
        col3.metric("Total Stations", f"{df['Station_Code'].nunique():,}")

        st.divider()

        st.subheader("About Railway Dataset")

        st.write(
            "This dashboard uses a verified railway "
            "schedule dataset for train enquiry and analysis."
        )

        st.success("Railway dataset connected successfully!")

    # TRAIN ENQUIRY PAGE
    elif menu == "Train Enquiry":

        st.title("🔍 Train Enquiry")
        st.write("Find direct trains between two stations.")

        stations = (
            df[["Station_Code", "Station_Name"]]
            .drop_duplicates()
            .sort_values("Station_Name")
        )

        col1, col2 = st.columns(2)

        with col1:
            source = st.selectbox(
                "Starting Station",
                stations["Station_Code"].unique(),
                format_func=lambda code: (
                    stations.loc[
                        stations["Station_Code"] == code,
                        "Station_Name"
                    ].iloc[0] + f" ({code})"
                )
            )

        with col2:
            destination = st.selectbox(
                "Destination Station",
                stations["Station_Code"].unique(),
                format_func=lambda code: (
                    stations.loc[
                        stations["Station_Code"] == code,
                        "Station_Name"
                    ].iloc[0] + f" ({code})"
                )
            )

        if st.button("Search Trains", type="primary"):

            if source == destination:
                st.warning("Please select different stations.")

            else:
                results = []

                sorted_df = df.sort_values(
                    ["Train_No", "Route_Number", "Distance"]
                )

                for (train_no, route_no), group in sorted_df.groupby(
                    ["Train_No", "Route_Number"]
                ):

                    source_rows = group[
                        group["Station_Code"] == source
                    ]

                    destination_rows = group[
                        group["Station_Code"] == destination
                    ]

                    if not source_rows.empty and not destination_rows.empty:

                        source_row = source_rows.iloc[0]
                        destination_row = destination_rows.iloc[0]

                        if source_row["Distance"] < destination_row["Distance"]:

                            departure = pd.to_timedelta(
                                source_row["Departure_Time"]
                            )

                            arrival = pd.to_timedelta(
                                destination_row["Arrival_time"]
                            )

                            duration = arrival - departure

                            if duration < pd.Timedelta(0):
                                duration += pd.Timedelta(days=1)

                            results.append({
                                "Train Number": train_no,
                                "Departure": source_row["Departure_Time"],
                                "Arrival": destination_row["Arrival_time"],
                                "Duration": duration
                            })

                if results:

                    result_df = pd.DataFrame(results)

                    result_df = result_df.sort_values(
                        by="Duration"
                    )

                    result_df["Duration"] = result_df["Duration"].apply(
                        format_duration
                    )

                    st.success(
                        f"{len(result_df)} direct trains found!"
                    )

                    st.metric(
                        "Available Direct Trains",
                        len(result_df)
                    )

                    st.subheader("🚆 Train Results")

                    st.dataframe(
                        result_df,
                        use_container_width=True,
                        hide_index=True
                    )

                    csv_data = result_df.to_csv(
                        index=False
                    ).encode("utf-8")

                    st.download_button(
                        label="⬇️ Download Results",
                        data=csv_data,
                        file_name="train_search_results.csv",
                        mime="text/csv"
                    )

                else:
                    st.warning("No direct trains found for this route.")

    # DATA ANALYTICS PAGE
    elif menu == "Data Analytics":

        st.title("📊 Railway Data Analytics")

        st.write(
            "Explore railway traffic and route distance statistics."
        )

        st.divider()

        # Top 10 Busiest Stations
        st.subheader("🚉 Top 10 Busiest Railway Stations")

        station_traffic = (
            df.groupby(["Station_Code", "Station_Name"])["Train_No"]
            .nunique()
            .reset_index(name="Total Trains")
            .sort_values("Total Trains", ascending=False)
            .head(10)
        )

        st.bar_chart(
            station_traffic.set_index("Station_Name")["Total Trains"]
        )

        st.dataframe(
            station_traffic,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # Route Distance Analysis
        st.subheader("🛤️ Route Distance Distribution")

        route_summary = (
            df.groupby(["Train_No", "Route_Number"])["Distance"]
            .max()
            .reset_index(name="Route_Distance")
        )

        route_summary["Route_Category"] = pd.cut(
            route_summary["Route_Distance"],
            bins=[-float("inf"), 100, 500, float("inf")],
            labels=["Short", "Medium", "Long"]
        )

        route_distribution = (
            route_summary["Route_Category"]
            .value_counts()
            .reindex(["Short", "Medium", "Long"], fill_value=0)
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("Short Routes", f"{route_distribution['Short']:,}")
        col2.metric("Medium Routes", f"{route_distribution['Medium']:,}")
        col3.metric("Long Routes", f"{route_distribution['Long']:,}")

        st.bar_chart(route_distribution)

        st.success("Railway analytics generated successfully!")

        # ABOUT PAGE
    elif menu == "About":

        st.title("🚆 About This Project")

        st.write(
            "Train Schedule Analysis and Interactive Route "
            "Enquiry System is a Python-based application "
            "developed to explore and analyze Indian railway schedules."
        )

        st.divider()

        st.subheader("🎯 Project Objectives")

        st.write("""
        - Analyze railway train schedule data.
        - Clean and preprocess railway records.
        - Identify busiest railway stations.
        - Analyze train routes and journey distances.
        - Find direct trains between two stations.
        """)

        st.divider()

        st.subheader("🛠️ Technologies Used")

        col1, col2, col3 = st.columns(3)

        col1.info("Python")
        col2.info("Pandas")
        col3.info("Streamlit")

        st.divider()

        st.subheader("📂 Dataset Information")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Records", f"{len(df):,}")
        col2.metric("Total Trains", f"{df['Train_No'].nunique():,}")
        col3.metric("Total Stations", f"{df['Station_Code'].nunique():,}")

        st.divider()

        st.subheader("⚙️ Main Features")

        st.write("""
        1. Interactive train enquiry.
        2. Direct train search between stations.
        3. Top 10 busiest station analysis.
        4. Route distance classification.
        5. Downloadable train search results.
        """)

        st.divider()

        st.warning(
            "Note: This application uses a static railway timetable "
            "dataset. It does not provide live train locations, "
            "real-time delays or seat availability."
        )

        st.caption("Developed using Python, Pandas and Streamlit.")

except FileNotFoundError:

    st.error(
        "Dataset file not found. Please check "
        "verified_train_schedule.csv location."
    )

except Exception as e:

    st.error(f"Something went wrong: {e}")