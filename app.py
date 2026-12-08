
# ============================================================
# SMART CITY TRAFFIC AND ROAD SAFETY ANALYTICS SYSTEM
# ============================================================

# 1. IMPORT LIBRARIES
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# 2. PAGE CONFIGURATION
st.set_page_config(
    page_title="Smart City Traffic Analytics",
    page_icon="🚦",
    layout="wide"
)
# 3. PASTEL THEME DESIGN
st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F8F0F4 !important;
    color: #263B62 !important;
}
/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #E9DADD !important;
}

/* Main headings */
h1, h2, h3, p, label {
    color: #263B62 !important;
}

/* KPI cards */
[data-testid="stMetric"] {
    background: #FCE0EB !important;
    border: 1px solid #E8CFE0;
    padding: 18px;
    border-radius: 15px;
}

/* KPI text */
[data-testid="stMetricLabel"],
[data-testid="stMetricValue"] {
    color: #263B62 !important;
}

/* Sidebar text */
[data-testid="stSidebar"] * {
    color: #263B62;
}

</style>
""", unsafe_allow_html=True)



# 4. COLOUR PALETTE

pastel_colors = [
    "#F49AB8",
    "#A8CCF5",
    "#FFD0A8",
    "#C8B8F0",
    "#A8DED2",
    "#F7C6DC",
    "#B8C9E8"
]

# 5. LOAD PROJECT DATASETS

BASE_DIR = Path(__file__).parent

try:
    accident_df = pd.read_csv(BASE_DIR / "delhi_accidents_clean.csv")
    traffic_df = pd.read_csv(BASE_DIR / "delhi_traffic_clean.csv")
    weather_df = pd.read_csv(BASE_DIR / "delhi_weather_clean.csv")
    location_df = pd.read_csv(BASE_DIR / "delhi_location_master.csv")

except FileNotFoundError as e:
    st.error(f"Dataset file not found: {e}")
    st.stop()

# 6. DATA PREPARATION

accident_df["Accident_Date"] = pd.to_datetime(
    accident_df["Accident_Date"], errors="coerce"
)

traffic_df["Observation_Date"] = pd.to_datetime(
    traffic_df["Observation_Date"], errors="coerce"
)

weather_df["Date"] = pd.to_datetime(
    weather_df["Date"], errors="coerce"
)

# 7. APPLICATION HEADER
st.markdown(
    "<h1 style='color:#FFFFFF;'>Smart City Traffic Analytics</h1>",
    unsafe_allow_html=True
)
st.subheader("Delhi Road Safety and Traffic Monitoring")

st.write(
    "An interactive analytics application to understand "
    "road accidents, traffic patterns, weather conditions "
    "and road safety indicators."
)

st.divider()

st.success("All four project datasets loaded successfully!")

# SIDEBAR NAVIGATION
page = st.sidebar.radio(
    "Select Dashboard",
    [
        "Home",
        "Accident Analysis",
        "Traffic Analysis",
        "Weather Analysis",
        "Road Safety Analysis",
        "Data Explorer"
    ],  key="dashboard_navigation"
)

# HOME PAGE
if page == "Home":
    st.title("🚦 Smart City Traffic & Road Safety Analytics System")
    st.subheader("Delhi Road Safety and Traffic Monitoring")

    st.write("Welcome to the Smart City Analytics Dashboard.")

    st.divider()

    st.success("All four project datasets loaded successfully!")

    st.subheader("Dataset Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Accident Records", f"{len(accident_df):,}")
    c2.metric("Traffic Records", f"{len(traffic_df):,}")
    c3.metric("Weather Records", f"{len(weather_df):,}")
    c4.metric("Locations", f"{len(location_df):,}")



# ==================================================
# ACCIDENT ANALYSIS DASHBOARD
# ==================================================

if page == "Accident Analysis":

    # FILTERS
    st.subheader("Filter Accident Data")

    filter_df = accident_df.copy()
    filter_df["Accident_Date"] = pd.to_datetime(
        filter_df["Accident_Date"], errors="coerce"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        location_options = ["All Locations"] + sorted(
            filter_df["Location"].dropna().unique().tolist()
        )
        selected_location = st.selectbox(
            "Select Location", location_options
        )

    with col2:
        severity_options = ["All Severities"] + sorted(
            filter_df["Accident_Severity"].dropna().unique().tolist()
        )
        selected_severity = st.selectbox(
            "Select Accident Severity", severity_options
        )

    with col3:
        min_date = filter_df["Accident_Date"].min().date()
        max_date = filter_df["Accident_Date"].max().date()

        selected_dates = st.date_input(
            "Select Date Range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date
        )

    filtered_accident_df = filter_df.copy()

    if selected_location != "All Locations":
        filtered_accident_df = filtered_accident_df[
            filtered_accident_df["Location"] == selected_location
        ]

    if selected_severity != "All Severities":
        filtered_accident_df = filtered_accident_df[
            filtered_accident_df["Accident_Severity"] == selected_severity
        ]

    if len(selected_dates) == 2:
        filtered_accident_df = filtered_accident_df[
            filtered_accident_df["Accident_Date"].dt.date.between(
                selected_dates[0], selected_dates[1]
            )
        ]

    st.write("Filtered Records:", len(filtered_accident_df))
    st.divider()


    st.title("🚨 Accident Analysis Dashboard")
    st.write("Analysis of accident patterns and road safety in Delhi")

    st.divider()

    # KPI CARDS
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Accidents", f"{len(filtered_accident_df):,}")

    col2.metric(
        "Total Casualties",
        f"{filtered_accident_df['Casualties'].sum():,.0f}"
    )

    col3.metric(
        "Fatal Accidents",
        f"{(filtered_accident_df['Accident_Severity'] == 'Fatal').sum():,}"
    )

    col4.metric(
        "Locations Covered",
        f"{filtered_accident_df['Location_ID'].nunique():,}"
    )

    st.divider()

    # ACCIDENT SEVERITY
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Accidents by Severity")

        severity = filtered_accident_df["Accident_Severity"].value_counts().reset_index()
        severity.columns = ["Severity", "Accidents"]

        fig = px.pie(
            severity,
            names="Severity",
            values="Accidents",
            hole=0.45,
            title="Accident Severity Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Accidents by Vehicle Type")

        vehicle = filtered_accident_df["Vehicle_Type"].value_counts().reset_index()
        vehicle.columns = ["Vehicle Type", "Accidents"]

        fig = px.bar(
            vehicle,
            x="Vehicle Type",
            y="Accidents",
            color="Vehicle Type",
            title="Vehicle-wise Accident Count"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.divider()


    # MONTHLY ACCIDENT TREND
    st.subheader("📅 Monthly Accident Trend")

    monthly = filtered_accident_df.copy()
    monthly["Month"] = monthly["Accident_Date"].dt.to_period("M").astype(str)

    monthly_data = (
        monthly.groupby("Month")
        .size()
        .reset_index(name="Accidents")
    )

    fig = px.line(
        monthly_data,
        x="Month",
        y="Accidents",
        markers=True,
        title="Monthly Accident Trend"
    )

    st.plotly_chart(fig, use_container_width=True)

    # LOCATION-WISE ACCIDENTS
    st.subheader("📍 Top 10 Accident Locations")

    location_data = (
        filtered_accident_df["Location"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    location_data.columns = ["Location", "Accidents"]

    fig = px.bar(
        location_data,
        x="Accidents",
        y="Location",
        orientation="h",
        title="Top 10 Accident-Prone Locations"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==================================================
# TRAFFIC & ENVIRONMENTAL ANALYSIS DASHBOARD
# ==================================================

if page == "Traffic Analysis":

    st.title("🚦 Traffic & Environmental Analysis")
    st.write("Analysis of traffic volume, vehicle movement and road conditions in Delhi")

    st.divider()

    # KPI CARDS
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Observations", f"{len(traffic_df):,}")

    col2.metric(
        "Total Vehicles Recorded",
        f"{traffic_df['Vehicle_Count'].sum():,}"
    )

    col3.metric(
        "Total Roads",
        f"{traffic_df['Road_Name'].nunique():,}"
    )

    col4.metric(
        "Average Vehicle Count",
        f"{traffic_df['Vehicle_Count'].mean():,.0f}"
    )

    st.divider()

    # HOURLY TRAFFIC ANALYSIS
    st.subheader("🕒 Hourly Traffic Pattern")

    hourly = (
        traffic_df.groupby("Observation_Hour")["Vehicle_Count"]
        .mean()
        .reset_index()
    )

    fig = px.line(
        hourly,
        x="Observation_Hour",
        y="Vehicle_Count",
        markers=True,
        title="Average Traffic Volume by Hour"
    )

    st.plotly_chart(fig, use_container_width=True)

    # VEHICLE COMPOSITION
    st.subheader("🚗 Vehicle Category Distribution")

    vehicle_columns = [
        "Two_Wheelers",
        "Cars",
        "Autos",
        "Buses_Trucks"
    ]

    vehicle_totals = traffic_df[vehicle_columns].sum().reset_index()
    vehicle_totals.columns = ["Vehicle Type", "Count"]

    fig = px.pie(
        vehicle_totals,
        names="Vehicle Type",
        values="Count",
        hole=0.45,
        title="Traffic Vehicle Composition"
    )

    st.plotly_chart(fig, use_container_width=True)
if page == "Traffic Analysis":

    st.divider()

    # WEATHER-RELATED ACCIDENT ANALYSIS
    st.subheader("🌦️ Accidents by Weather Condition")

    weather_accidents = (
        accident_df.groupby("Weather_Condition")
        .size()
        .reset_index(name="Accidents")
        .sort_values("Accidents", ascending=False)
    )

    fig = px.bar(
        weather_accidents,
        x="Weather_Condition",
        y="Accidents",
        color="Weather_Condition",
        title="Accidents under Different Weather Conditions"
    )

    st.plotly_chart(fig, use_container_width=True)

    # LOCATION-WISE TRAFFIC
    st.subheader("📍 Top 10 Traffic Locations")

    location_traffic = (
        traffic_df.groupby("Road_Name")["Vehicle_Count"]
        .sum()
        .reset_index()
        .sort_values("Vehicle_Count", ascending=False)
        .head(10)
    )

    fig = px.bar(
        location_traffic,
        x="Vehicle_Count",
        y="Road_Name",
        orientation="h",
        title="Top 10 Roads by Recorded Traffic Volume"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==================================================
# WEATHER ANALYSIS DASHBOARD
# ==================================================

if page == "Weather Analysis":

    st.title("🌦️ Weather Analysis Dashboard")
    st.write("Analysis of weather conditions in Delhi")

    st.divider()

    # KPI CARDS
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Weather Records",
        f"{len(weather_df):,}"
    )

    col2.metric(
        "Average Temperature",
        f"{weather_df['Temperature'].mean():.1f} °C"
    )

    col3.metric(
        "Total Rainfall",
        f"{weather_df['Rainfall'].sum():,.1f} mm"
    )

    col4.metric(
        "Average Humidity",
        f"{weather_df['Humidity'].mean():.1f}%"
    )

    st.divider()

    # TEMPERATURE TREND
    st.subheader("🌡️ Temperature Trend")

    fig = px.line(
        weather_df,
        x="Date",
        y="Temperature",
        title="Daily Temperature Trend",
        markers=True
    )

    st.plotly_chart(fig, use_container_width=True)

    # RAINFALL TREND
    st.subheader("🌧️ Rainfall Analysis")

    fig = px.bar(
        weather_df,
        x="Date",
        y="Rainfall",
        title="Daily Rainfall Trend"
    )

    st.plotly_chart(fig, use_container_width=True)

    # WEATHER CATEGORY
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Weather Category Distribution")

        category = (
            weather_df["Weather_Category"]
            .value_counts()
            .reset_index()
        )

        category.columns = ["Weather Category", "Days"]

        fig = px.pie(
            category,
            names="Weather Category",
            values="Days",
            hole=0.45
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Humidity vs Temperature")

        fig = px.scatter(
            weather_df,
            x="Temperature",
            y="Humidity",
            color="Weather_Category",
            title="Temperature and Humidity Relationship"
        )

        st.plotly_chart(fig, use_container_width=True)

# ==================================================
# ROAD SAFETY ANALYSIS DASHBOARD
# ==================================================

if page == "Road Safety Analysis":

    st.title("🛣️ Road Safety Analysis Dashboard")
    st.write("Identifying road conditions and accident-prone areas in Delhi")

    st.divider()

    # KPI CARDS
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Accidents",
        f"{len(accident_df):,}"
    )

    col2.metric(
        "Fatal Accidents",
        f"{(accident_df['Accident_Severity'] == 'Fatal').sum():,}"
    )

    col3.metric(
        "Weekend Accidents",
        f"{accident_df['Is_Weekend'].sum():,}"
    )

    col4.metric(
        "Peak Hour Accidents",
        f"{accident_df['Is_Peak_Hour'].sum():,}"
    )

    st.divider()

    # ROAD CONDITION ANALYSIS
    st.subheader("🛣️ Accidents by Road Condition")

    road_data = (
        accident_df.groupby("Road_Condition")
        .size()
        .reset_index(name="Accidents")
        .sort_values("Accidents", ascending=False)
    )

    fig = px.bar(
        road_data,
        x="Road_Condition",
        y="Accidents",
        color="Road_Condition",
        title="Accidents by Road Condition"
    )

    st.plotly_chart(fig, use_container_width=True)

    # DAY OF WEEK ANALYSIS
    st.subheader("📅 Accidents by Day of Week")

    day_order = [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"
    ]

    day_data =accident_df["Day_Of_Week"].value_counts().reindex(day_order).reset_index()
    day_data.columns = ["Day", "Accidents"]

    fig = px.bar(
        day_data,
        x="Day",
        y="Accidents",
        title="Weekly Accident Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ACCIDENTS BY HOUR
    st.subheader("⏰ Accidents by Hour")

    hour_data = (accident_df.groupby("Accident_Hour")
        .size()
        .reset_index(name="Accidents")
    )

    fig = px.line(
        hour_data,
        x="Accident_Hour",
        y="Accidents",
        markers=True,
        title="Accident Frequency by Hour"
    )

    st.plotly_chart(fig, use_container_width=True)
if page == "Road Safety Analysis":

    st.divider()

    # ACCIDENT HOTSPOT MAP
    st.subheader("📍 Accident Hotspot Map")

    map_data = accident_df.copy()

    map_data["Latitude"] = pd.to_numeric(map_data["Latitude"], errors="coerce")
    map_data["Longitude"] = pd.to_numeric(map_data["Longitude"], errors="coerce")

    map_data = map_data.dropna(subset=["Latitude", "Longitude"])

    if not map_data.empty:
        fig = px.scatter(
            map_data,
            x="Longitude",
            y="Latitude",
            color="Accident_Severity",
            hover_name="Location",
            hover_data=["Casualties", "Vehicle_Type"],
            title="Accident Locations in Delhi"
        )

        fig.update_layout(
            height=500,
            xaxis_title="Longitude",
            yaxis_title="Latitude",
            template="plotly_white"
        )

        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No valid location coordinates available.")

# ==================================================
# DATA EXPLORER
# ==================================================

if page == "Data Explorer":

    st.title("📊 Project Data Explorer")
    st.write("Explore and filter all project datasets.")

    dataset_choice = st.selectbox(
        "Select Dataset",
        ["Accident Data", "Traffic Data", "Weather Data", "Location Data"]
    )

    if dataset_choice == "Accident Data":
        selected_df = accident_df
    elif dataset_choice == "Traffic Data":
        selected_df = traffic_df
    elif dataset_choice == "Weather Data":
        selected_df = weather_df
    else:
        selected_df = location_df

    st.subheader(dataset_choice)

    search = st.text_input("Search records")

    if search:
        filtered_df = selected_df[
            selected_df.astype(str).apply(
                lambda col: col.str.contains(search, case=False, na=False)
            ).any(axis=1)
        ]
    else:
        filtered_df = selected_df

    st.write("Total Records:", len(filtered_df))

    st.dataframe(filtered_df, use_container_width=True)

    st.download_button(
        "Download Dataset CSV",
        filtered_df.to_csv(index=False),
        file_name="project_dataset.csv",
        mime="text/csv"
    )






       
