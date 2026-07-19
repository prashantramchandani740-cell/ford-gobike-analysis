import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Ford GoBike Dashboard",
    page_icon="🚴",
    layout="wide"
)

# ==========================================================
# CUSTOM CSS
# ==========================================================

st.markdown("""
<style>

.main {
    background-color: #F8FAFC;
}

h1 {
    color: #0F172A;
    font-weight: 700;
}

h2,h3 {
    color: #1E293B;
}

div[data-testid="metric-container"]{
    background: white;
    padding:18px;
    border-radius:14px;
    border:1px solid #E2E8F0;
    box-shadow:0 2px 10px rgba(0,0,0,0.08);
}

section[data-testid="stSidebar"]{
    background:#0F172A;
}

section[data-testid="stSidebar"] *{
    color:white;
}

</style>
""", unsafe_allow_html=True)

df = pd.read_csv("Data/ford_gobike_final_sample.csv")

# ==========================================================
# SIDEBAR FILTERS
# ==========================================================

st.sidebar.title("🚴 Ford GoBike")

st.sidebar.markdown("---")

st.sidebar.header("Dashboard Filters")

selected_user = st.sidebar.selectbox(
    "Select User Type",
    ["All"] + sorted(df["user_type"].unique().tolist())
)

selected_gender = st.sidebar.selectbox(
    "Select Gender",
    ["All"] + sorted(df["member_gender"].dropna().unique().tolist())
)

filtered_df = df.copy()

if selected_user != "All":
    filtered_df = filtered_df[filtered_df["user_type"] == selected_user]

if selected_gender != "All":
    filtered_df = filtered_df[filtered_df["member_gender"] == selected_gender]

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🏠 Dashboard",
    "📈 Trip Analytics",
    "👤 Rider Analytics",
    "📍 Station Intelligence",
    "📋 Executive Summary"
])



# ==========================================================
# TAB 1 : OVERVIEW
# ==========================================================

with tab1:

    st.title("🚴 Ford GoBike Analytics Dashboard")

    st.caption(
    "Interactive visualization platform for exploring bike-sharing demand, "
    "rider demographics, travel behaviour and station performance."
)

    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)

    total_trips = len(filtered_df)
    total_stations = filtered_df["start_station_name"].nunique()

    subscribers = (filtered_df["user_type"] == "Subscriber").sum()

    customers = (filtered_df["user_type"] == "Customer").sum()

    col1.metric("🚴 Total Trips", f"{total_trips:,}")
    col2.metric("📍 Stations", total_stations)
    col3.metric("👤 Subscribers", f"{subscribers:,}")
    col4.metric("🧑 Customers", f"{customers:,}")

    st.markdown("---")

    st.subheader("📌 Dashboard Highlights")

    col1, col2 = st.columns(2)

    with col1:
        st.success(f"""
    ✅ Total Trips Recorded: **{len(filtered_df):,}**

    ✅ Active Bike Stations: **{filtered_df['start_station_name'].nunique()}**
    """)

    with col2:
        st.info(f"""
    🚴 Subscriber Trips: **{subscribers:,}**

    👤 Customer Trips: **{customers:,}**
    """)

    st.markdown("---")

    st.markdown("---")

    st.subheader("📊 Dataset Snapshot")

    c1, c2, c3 = st.columns(3)

    c1.metric("Rows", f"{len(filtered_df):,}")
    c2.metric("Columns", filtered_df.shape[1])
    c3.metric("Features", len(filtered_df.columns))

    st.markdown("---")

    colA, colB, colC = st.columns(3)

    with colA:
        st.success("📈 Analyze trip demand across different hours and weekdays.")

    with colB:
        st.warning("👥 Explore rider demographics and membership behaviour.")

    with colC:
        st.info("📍 Discover the busiest bike stations and travel hotspots.")

    st.markdown(
    """
    <div style='text-align:center; color:#A0AEC0; padding:15px 0;'>
        <h5 style='margin-bottom:5px;'>🚴 Ford GoBike Analytics Dashboard</h5>
        <p style='margin:0;'>
            Developed by <b>Prashant Ramchandani</b>
        </p>
        <p style='margin:4px 0 0 0; font-size:14px;'>
            Built using Python • Pandas • Plotly • Streamlit
        </p>
    </div>
    """,
    unsafe_allow_html=True
    )

# ==========================================================
# TAB 2 : TRIP ANALYSIS
# ==========================================================

with tab2:

    st.title("📈 Trip Analysis Dashboard")
    st.caption("Analyze travel demand, trip duration and riding patterns.")

    st.markdown("---")

   

    st.markdown("### 🚀 Trip Performance")

    col1, col2, col3, col4 = st.columns(4)

    total_trips = len(filtered_df)

    avg_duration = filtered_df["duration_sec"].mean() / 60

    weekend_percent = (
        filtered_df["is_weekend"].mean() * 100
    )

    peak_hour = (
        filtered_df["hour"]
        .mode()[0]
    )

    col1.metric("Total Trips", f"{total_trips:,}")

    col2.metric("Avg Duration", f"{avg_duration:.1f} min")

    col3.metric("Weekend Trips", f"{weekend_percent:.1f}%")

    col4.metric("Peak Hour", f"{peak_hour}:00")

    st.markdown("---")

    # ==================================================
    # Trips by Hour
    # ==================================================

    hourly = (
        filtered_df
        .groupby("hour")
        .size()
        .reset_index(name="Trips")
    )

    fig = px.line(
        hourly,
        x="hour",
        y="Trips",
        markers=True,
        title="Trips Across the Day"
    )

    fig.update_layout(
    template="plotly_white",
    height=450,
    title_x=0.5,
    showlegend=False,
    margin=dict(
        l=20,
        r=20,
        t=60,
        b=20
    )
)

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    left, right = st.columns(2)

    # ==========================================
    # Weekday Analysis
    # ==========================================

    with left:

        order = [
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday",
            "Sunday"
        ]

        weekday = (
            filtered_df["day_of_week"]
            .value_counts()
            .reindex(order)
            .reset_index()
        )

        weekday.columns = ["Day", "Trips"]

        fig = px.bar(
            weekday,
            x="Day",
            y="Trips",
            color="Trips",
            title="Trips by Weekday"
        )

        fig.update_layout(
    template="plotly_white",
    height=450,
    title_x=0.5,
    showlegend=False,
    margin=dict(
        l=20,
        r=20,
        t=60,
        b=20
    )
)

        st.plotly_chart(fig, use_container_width=True)

    # ==========================================
    # Time of Day
    # ==========================================

    with right:

        tod = (
            filtered_df["time_of_day"]
            .value_counts()
            .reset_index()
        )

        tod.columns = ["Time", "Trips"]

        fig = px.pie(
            tod,
            names="Time",
            values="Trips",
            hole=0.55,
            title="Trips by Time of Day"
        )

        fig.update_layout(
    template="plotly_white",
    height=450,
    title_x=0.5,
    showlegend=False,
    margin=dict(
        l=20,
        r=20,
        t=60,
        b=20
    )
)

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ==================================================
    # Trip Duration
    # ==================================================

    fig = px.histogram(
        filtered_df,
        x="duration_sec",
        nbins=50,
        title="Trip Duration Distribution"
    )

    fig.update_layout(
    template="plotly_white",
    height=450,
    title_x=0.5,
    showlegend=False,
    margin=dict(
        l=20,
        r=20,
        t=60,
        b=20
    )
)

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    st.markdown(
    """
    <div style='text-align:center; color:#A0AEC0; padding:15px 0;'>
        <h5 style='margin-bottom:5px;'>🚴 Ford GoBike Analytics Dashboard</h5>
        <p style='margin:0;'>
            Developed by <b>Prashant Ramchandani</b>
        </p>
        <p style='margin:4px 0 0 0; font-size:14px;'>
            Built using Python • Pandas • Plotly • Streamlit
        </p>
    </div>
    """,
    unsafe_allow_html=True
    )

    # ==========================================================
# TAB 3 : RIDER INSIGHTS
# ==========================================================

with tab3:

    st.title("👥 Rider Insights")
    st.caption("Explore rider demographics and membership patterns.")

    st.markdown("### 👤 Rider Overview")

    c1, c2, c3 = st.columns(3)

    avg_age = filtered_df["age"].mean()

    male = (filtered_df["member_gender"] == "Male").sum()

    female = (filtered_df["member_gender"] == "Female").sum()

    c1.metric("Average Age", f"{avg_age:.1f} Years")

    c2.metric("Male Riders", f"{male:,}")

    c3.metric("Female Riders", f"{female:,}")

    st.markdown("---")

    left, right = st.columns(2)

    # User Type

    with left:

        user = (
            filtered_df["user_type"]
            .value_counts()
            .reset_index()
        )

        user.columns = ["User Type", "Trips"]

        fig = px.pie(
            user,
            names="User Type",
            values="Trips",
            hole=0.55,
            title="User Type Distribution"
        )

        fig.update_layout(
    template="plotly_white",
    height=450,
    title_x=0.5,
    showlegend=False,
    margin=dict(
        l=20,
        r=20,
        t=60,
        b=20
    )
)

        st.plotly_chart(fig, use_container_width=True)

    # Gender

    with right:

        gender = (
            filtered_df["member_gender"]
            .value_counts()
            .reset_index()
        )

        gender.columns = ["Gender", "Trips"]

        fig = px.bar(
            gender,
            x="Gender",
            y="Trips",
            color="Gender",
            title="Gender Distribution"
        )

        fig.update_layout(
    template="plotly_white",
    height=450,
    title_x=0.5,
    showlegend=False,
    margin=dict(
        l=20,
        r=20,
        t=60,
        b=20
    )
)

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    left2, right2 = st.columns(2)

    # Age Distribution

    with left2:

        fig = px.histogram(
            filtered_df,
            x="age",
            nbins=30,
            title="Age Distribution"
        )

        fig.update_layout(
    template="plotly_white",
    height=450,
    title_x=0.5,
    showlegend=False,
    margin=dict(
        l=20,
        r=20,
        t=60,
        b=20
    )
)

        st.plotly_chart(fig, use_container_width=True)

    # Weekend Analysis

    with right2:

        weekend = (
            filtered_df["is_weekend"]
            .value_counts()
            .reset_index()
        )

        weekend.columns = ["Weekend", "Trips"]

        weekend["Weekend"] = weekend["Weekend"].replace({
            False: "Weekday",
            True: "Weekend"
        })

        fig = px.bar(
            weekend,
            x="Weekend",
            y="Trips",
            color="Weekend",
            title="Weekend vs Weekday Trips"
        )

        fig.update_layout(
        template="plotly_white",
        height=450,
        title_x=0.5,
        showlegend=False,
        margin=dict(
        l=20,
        r=20,
        t=60,
        b=20
    )
)

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    st.markdown(
    """
    <div style='text-align:center; color:#A0AEC0; padding:15px 0;'>
        <h5 style='margin-bottom:5px;'>🚴 Ford GoBike Analytics Dashboard</h5>
        <p style='margin:0;'>
            Developed by <b>Prashant Ramchandani</b>
        </p>
        <p style='margin:4px 0 0 0; font-size:14px;'>
            Built using Python • Pandas • Plotly • Streamlit
        </p>
    </div>
    """,
    unsafe_allow_html=True
    )

        # ==========================================================
# TAB 4 : STATION ANALYTICS
# ==========================================================

with tab4:

    st.title("📍 Station Analytics")
    st.caption("Explore station activity, popularity and geographical distribution.")

    st.markdown("### 🚉 Network Overview")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Start Stations",
        filtered_df["start_station_name"].nunique()
    )

    c2.metric(
        "End Stations",
        filtered_df["end_station_name"].nunique()
    )

    busiest_station = (
        filtered_df["start_station_name"]
        .mode()[0]
    )

    c3.metric(
        "Most Popular Station",
        busiest_station
    )

    st.markdown("---")

    left, right = st.columns(2)

    # ==========================================
    # Top Start Stations
    # ==========================================

    with left:

        start_station = (
            filtered_df["start_station_name"]
            .value_counts()
            .head(10)
            .reset_index()
        )

        start_station.columns = ["Station", "Trips"]

        fig = px.bar(
            start_station,
            x="Trips",
            y="Station",
            orientation="h",
            color="Trips",
            title="Top 10 Start Stations"
        )

        fig.update_layout(
        template="plotly_white",
        height=450,
        title_x=0.5,
        showlegend=False,
        margin=dict(
        l=20,
        r=20,
        t=60,
        b=20
        )
        )

        st.plotly_chart(fig, use_container_width=True)

    # ==========================================
    # Top End Stations
    # ==========================================

    with right:

        end_station = (
            filtered_df["end_station_name"]
            .value_counts()
            .head(10)
            .reset_index()
        )

        end_station.columns = ["Station", "Trips"]

        fig = px.bar(
            end_station,
            x="Trips",
            y="Station",
            orientation="h",
            color="Trips",
            title="Top 10 End Stations"
        )

        fig.update_layout(
    template="plotly_white",
    height=450,
    title_x=0.5,
    showlegend=False,
    margin=dict(
        l=20,
        r=20,
        t=60,
        b=20
    )
)

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    st.subheader("🗺️ Station Locations")

    station_map = filtered_df[
        [
            "start_station_latitude",
            "start_station_longitude"
        ]
    ].rename(
        columns={
            "start_station_latitude": "lat",
            "start_station_longitude": "lon"
        }
    )

    st.map(station_map)

    st.markdown("---")

    st.subheader("🚴 Most Popular Routes")

    routes = (
    filtered_df.groupby(
        ["start_station_name", "end_station_name"]
    )
    .size()
    .reset_index(name="Trips")
    .sort_values("Trips", ascending=False)
    .head(10)
    )

    routes["Route"] = (
    routes["start_station_name"]
    + " ➜ "
    + routes["end_station_name"]
    )

    fig = px.bar(
    routes,
    x="Trips",
    y="Route",
    orientation="h",
    color="Trips",
    title="Top 10 Most Frequently Used Routes"
    )

    fig.update_layout(
    template="plotly_white",
    height=450,
    title_x=0.5,
    showlegend=False,
    margin=dict(
        l=20,
        r=20,
        t=60,
        b=20
    )
)

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    st.markdown(
    """
    <div style='text-align:center; color:#A0AEC0; padding:15px 0;'>
        <h5 style='margin-bottom:5px;'>🚴 Ford GoBike Analytics Dashboard</h5>
        <p style='margin:0;'>
            Developed by <b>Prashant Ramchandani</b>
        </p>
        <p style='margin:4px 0 0 0; font-size:14px;'>
            Built using Python • Pandas • Plotly • Streamlit
        </p>
    </div>
    """,
    unsafe_allow_html=True
    )

# ==========================================================
# TAB 5 : PROJECT SUMMARY
# ==========================================================

with tab5:

    st.title("📋 Project Summary")

    st.markdown("""
    ## 🎯 Project Objective

    The objective of this project is to analyze the Ford GoBike bike-sharing dataset
    and uncover meaningful travel patterns, rider behavior, and station performance
    through an interactive dashboard.

    ---

    ## 📊 Dataset Overview

    - Total Records Analyzed: {:,}
    - User Categories: Subscriber & Customer
    - Demographic Features: Age and Gender
    - Operational Features: Trip Duration, Time of Day, Stations
    - Geographic Information: Station Coordinates

    ---

    ## 🛠️ Technologies Used

    - Python
    - Pandas
    - Plotly Express
    - Streamlit

    ---

    ## 🔍 Key Insights

    ✅ Peak travel hours can be identified using hourly analysis.

    ✅ Subscriber trips dominate the bike-sharing system.

    ✅ Rider demographics help understand user behavior.

    ✅ Station analysis highlights high-demand locations.

    ✅ Route analysis reveals the most frequently travelled paths.

    ---

    ## 🚀 Future Scope

    • Demand forecasting using Machine Learning

    • Weather-based ride prediction

    • Real-time station occupancy dashboard

    • Trip recommendation system

    ---

    ### Thank you for exploring the Ford GoBike Analytics Dashboard.
    """.format(len(filtered_df)))

    st.markdown("---")

    st.markdown(
    """
    <div style='text-align:center; color:#A0AEC0; padding:15px 0;'>
        <h5 style='margin-bottom:5px;'>🚴 Ford GoBike Analytics Dashboard</h5>
        <p style='margin:0;'>
            Developed by <b>Prashant Ramchandani</b>
        </p>
        <p style='margin:4px 0 0 0; font-size:14px;'>
            Built using Python • Pandas • Plotly • Streamlit
        </p>
    </div>
    """,
    unsafe_allow_html=True
    )
