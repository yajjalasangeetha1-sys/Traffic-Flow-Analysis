import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Traffic Flow Analysis",
    page_icon="",
    layout="wide"
)

st.title(" Traffic Flow Analysis Dashboard")

st.write("Metro Interstate Traffic Analysis")

# Load dataset
df = pd.read_csv("data/processed/traffic_featured.csv")

# Convert date column
df["date_time"] = pd.to_datetime(df["date_time"])

st.success("Dataset loaded successfully")

# Display dataset
st.subheader("Traffic Dataset")
st.dataframe(df.head(10))

# Dataset information
st.subheader("Dataset Information")

col1, col2 = st.columns(2)

col1.metric("Total Records", len(df))
col2.metric("Total Columns", len(df.columns))
st.subheader("Traffic Volume Distribution")

import matplotlib.pyplot as plt
import seaborn as sns

fig, ax = plt.subplots(figsize=(10, 5))

sns.histplot(
    df["traffic_volume"],
    bins=30,
    kde=True,
    ax=ax
)

ax.set_title("Distribution of Traffic Volume")
ax.set_xlabel("Traffic Volume")
ax.set_ylabel("Frequency")

st.pyplot(fig)
st.subheader("Average Traffic by Hour")

hourly_traffic = df.groupby("hour")["traffic_volume"].mean()

st.bar_chart(hourly_traffic)
st.subheader("Weekday vs Weekend Traffic")

weekend_traffic = df.groupby("is_weekend")["traffic_volume"].mean()

weekend_traffic.index = weekend_traffic.index.map({
    False: "Weekday",
    True: "Weekend"
})

st.bar_chart(weekend_traffic)
st.subheader("Average Traffic by Weather")

weather_traffic = (
    df.groupby("weather_main")["traffic_volume"]
    .mean()
    .sort_values(ascending=False)
)

st.bar_chart(weather_traffic)
st.subheader("Machine Learning Model Comparison")

model_results = pd.read_csv(
    "data/processed/model_comparison.csv"
)

st.dataframe(model_results)

st.subheader("Model R2 Score Comparison")

st.bar_chart(
    model_results.set_index("Model")["R2 Score"]
)
st.subheader("Explore Traffic by Weather")

weather_options = ["All"] + sorted(df["weather_main"].dropna().unique().tolist())

selected_weather = st.selectbox(
    "Select Weather Condition",
    weather_options
)

if selected_weather == "All":
    filtered_df = df
else:
    filtered_df = df[df["weather_main"] == selected_weather]

st.write("Filtered Traffic Records:", len(filtered_df))

st.dataframe(
    filtered_df[["date_time", "weather_main", "traffic_volume"]].head(20)
)
st.subheader("Filter by Traffic Volume")

min_traffic = int(df["traffic_volume"].min())
max_traffic = int(df["traffic_volume"].max())

traffic_range = st.slider(
    "Select Traffic Volume Range",
    min_value=min_traffic,
    max_value=max_traffic,
    value=(min_traffic, max_traffic)
)

filtered_traffic = df[
    (df["traffic_volume"] >= traffic_range[0]) &
    (df["traffic_volume"] <= traffic_range[1])
]

st.write("Matching Records:", len(filtered_traffic))

st.dataframe(
    filtered_traffic[
        ["date_time", "traffic_volume", "weather_main"]
    ].head(20)
)
st.subheader("Traffic Level")

traffic_counts = df["traffic_level"].value_counts()

st.bar_chart(traffic_counts)

st.write("Traffic Level Counts:")
st.dataframe(
    traffic_counts.reset_index()
)
st.subheader("Traffic Analysis by Date")

df["date"] = df["date_time"].dt.date

date_range = st.date_input(
    "Select Date Range",
    value=(df["date"].min(), df["date"].max())
)

if len(date_range) == 2:
    start_date, end_date = date_range

    date_filtered_df = df[
        (df["date"] >= start_date) &
        (df["date"] <= end_date)
    ]

    st.write("Records Found:", len(date_filtered_df))

    st.line_chart(
        date_filtered_df.groupby("date")["traffic_volume"].mean()
    )
    st.sidebar.title("Traffic Analysis")

st.sidebar.write("Project Dashboard")

st.sidebar.markdown("---")

st.sidebar.subheader("Project Details")

st.sidebar.write("Dataset: Metro Interstate Traffic")

st.sidebar.write("Total Records: 48,187")

st.sidebar.write("Models: Linear Regression, Decision Tree, Random Forest")

st.sidebar.markdown("---")

st.sidebar.info(
    "This dashboard analyzes traffic patterns, "
    "weather conditions, and machine learning results."
)
st.markdown("---")

st.header("Project Conclusions")

st.write("""
1. Traffic volume varies across different hours of the day.

2. Weekday and weekend traffic patterns are different.

3. Weather conditions are associated with changes in traffic volume.

4. Rush-hour periods show different traffic patterns.

5. Machine learning models help predict traffic volume
   using weather and time-related features.
""")

st.success("Traffic Flow Analysis Dashboard Completed")