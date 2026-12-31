# ----------------------------------------------------------------------------------
# STEP 1: IMPORTS & PAGE CONFIGURATION
# ----------------------------------------------------------------------------------

# 1. Import Libraries
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
import matplotlib.pyplot as plt
import mysql.connector
from dotenv import load_dotenv
import os

# 2. Configure the dashboard page
st.set_page_config(
    page_title="🚚 LogiTrack Analytics Dashboard",
    page_icon="🚚",
    layout="wide",
)
# 3. Display dashboard title
st.title("🚚 🚚")
st.title("LogiTrack - Supply Chain & Logistics Performance Analytics")

# 4. Display introduction
st.markdown(
    "*Monitor real-time delivery KPIs, driver efficiency " \
    "route performance, and customer satisfaction.*"
)

# --------------------------------------------------
# LOGITRACK PROFESSIONAL CHART THEME
# --------------------------------------------------

pio.templates["logitrack"] = go.layout.Template(
    layout=go.Layout(
        font=dict(family="Arial", size=16, color="#24384D"),
        title=dict(font=dict(size=22, color="#14283F"), x=0.5),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        xaxis=dict(
            tickfont=dict(size=14), title_font=dict(size=16), gridcolor="#E5ECF2"
        ),
        yaxis=dict(
            tickfont=dict(size=14), title_font=dict(size=16), gridcolor="#E5ECF2"
        ),
        legend=dict(font=dict(size=14)),
        margin=dict(l=65, r=35, t=75, b=65),
    )
)

pio.templates.default = "logitrack"

# --------------------------------------------------
# PROFESSIONAL DASHBOARD STYLING
# --------------------------------------------------

st.markdown(
    """
<style>

/* Main page */
.stApp {
    background-color: #F5F7FA;
    color: #233247;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* Main headings */
h1 {
    color: #14283F !important;
    font-size: 34px !important;
    font-weight: 750 !important;
}

h2 {
    color: #1D4965 !important;
    font-size: 27px !important;
    font-weight: 700 !important;
}

h3 {
    color: #167D83 !important;
    font-size: 21px !important;
    font-weight: 650 !important;
}

/* Paragraphs and lists */
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    font-size: 16px !important;
    line-height: 1.7 !important;
    color: #34465A;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #EAF0F6;
    border-right: 1px solid #D6E0EA;
}

[data-testid="stSidebar"] h2 {
    color: #14283F !important;
    font-size: 23px !important;
}

[data-testid="stSidebar"] label {
    color: #29445F !important;
    font-size: 15px !important;
    font-weight: 600 !important;
}

/* Dropdowns and select boxes */
div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #B8C9D8 !important;
    border-radius: 8px !important;
    min-height: 43px !important;
}

div[data-baseweb="select"] span {
    font-size: 15px !important;
    color: #20364D !important;
}

/* Input fields */
[data-testid="stTextInput"] input {
    font-size: 15px !important;
    border-radius: 8px !important;
}

/* Tabs */
button[data-baseweb="tab"] {
    font-size: 15px !important;
    font-weight: 650 !important;
    color: #36536D !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #087F8C !important;
}

/* KPI cards */
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #DCE5ED;
    border-left: 4px solid #168C91;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(20, 40, 63, 0.05);
}

[data-testid="stMetricLabel"] {
    font-size: 14px !important;
    font-weight: 650 !important;
    color: #52677B !important;
}

[data-testid="stMetricValue"] {
    font-size: 28px !important;
    font-weight: 750 !important;
    color: #14283F !important;
}

/* Containers */
[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 12px;
    border-color: #DCE5ED;
}

/* Buttons */
.stButton > button {
    background-color: #087F8C;
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #075E68;
    color: white;
}

/* Dividers */
hr {
    border-color: #D6E0EA;
    margin-top: 24px;
    margin-bottom: 24px;
}

</style>
""",
    unsafe_allow_html=True,
)


# ----------------------------------------------------------------------------------
# STEP 2: DATABASE CONNECTION
# ----------------------------------------------------------------------------------

# pip install mysql-connector-python python-dotenv

# 1.Load database credentials from .env
load_dotenv()


# 2. MySQL database connection function
def get_connection():
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
    )
    return connection


# to execute SQL queries


def run_sql_query(query):
    connection = get_connection()

    try:
        df = pd.read_sql_query(query, connection)
        return df

    finally:
        connection.close()


# 4.Run your dashboard:
# streamlit run dashboard/app.py

# ----------------------------------------------------------------------------------
# STEP 3: Create a reusable data-loading function
# ----------------------------------------------------------------------------------

# 1. Function to retrieve data from MySQL


def load_data(query, params=None):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute(query, params or ())
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


# ----------------------------------------------------------------------------------
# STEP 4: Create the sidebar
# ----------------------------------------------------------------------------------

st.sidebar.title("Dashboard Filters")

# 1. Date / Month Filter
months = load_data("""
    SELECT DISTINCT DATE_FORMAT(shipment_dt, '%Y-%m') AS month
    FROM shipping
    ORDER BY month
""")

month_list = [row["month"] for row in months]

selected_month = st.sidebar.multiselect(
    "***Date / Month***", options=month_list, default=[], placeholder="Select months"
)

# 2. Delivery Status Filter
delivery_status = load_data("""
    SELECT DISTINCT status
    FROM delivery
    ORDER BY status
""")

deli_status_list = [row["status"] for row in delivery_status]

selected_delivery_status = st.sidebar.multiselect(
    "***Delivery Status***",
    options=deli_status_list,
    default=[],
    placeholder="Select delivery statuses",
)

# 3. Warehouse Filter
wh_status = load_data("""
    SELECT DISTINCT warehouse_id
    FROM warehouse
    ORDER BY warehouse_id
""")

wh_status_list = [row["warehouse_id"] for row in wh_status]

selected_wh_status = st.sidebar.multiselect(
    "***Warehouse***",
    options=wh_status_list,
    default=[],
    placeholder="Select warehouses",
)

# 4. Route Type Filter
rt_type = load_data("""
    SELECT DISTINCT route_type
    FROM route
    ORDER BY route_type
""")

rt_type_list = [row["route_type"] for row in rt_type]

selected_rt_status = st.sidebar.multiselect(
    "***Route Type***",
    options=rt_type_list,
    default=[],
    placeholder="Select route types",
)

# 5. Driver Filter
dr_type = load_data("""
    SELECT DISTINCT driver_id
    FROM driver
    ORDER BY driver_id
""")

dr_type_list = [row["driver_id"] for row in dr_type]

selected_dr_sidebar = st.sidebar.multiselect(
    "***Driver***", options=dr_type_list, default=[], placeholder="Select drivers"
)

# 6. Vehicle Type Filter
ve_type = load_data("""
    SELECT DISTINCT vehicle_type
    FROM vehicle
    ORDER BY vehicle_type
""")

ve_type_list = [row["vehicle_type"] for row in ve_type]

selected_ve_sidebar = st.sidebar.multiselect(
    "***Vehicle Type***",
    options=ve_type_list,
    default=[],
    placeholder="Select vehicle types",
)

# ----------------------------------------------------------------------------------
# STEP 5: Retrieve filtered dashboard data
# ----------------------------------------------------------------------------------

query = """
SELECT
    -- Delivery details
    d.delivery_id,
    d.status,
    d.delay_hours,

    -- Shipment details
    s.shipment_id,
    s.shipment_dt,
    s.weight_kg,

    -- Warehouse, driver and vehicle IDs
    s.warehouse_id,
    s.driver_id,
    s.vehicle_id,dr.experience,

    -- Route and vehicle details
    r.route_type,
    v.vehicle_type, 
    r.distance_km,
    v.capacity_kg,

    -- Descriptive names
    dr.name AS driver_name,
    w.name AS warehouse_name,

    -- Customer feedback
    f.rating

FROM delivery d
INNER JOIN shipping s
    ON d.shipment_id = s.shipment_id
INNER JOIN route r
    ON s.route_id = r.route_id
INNER JOIN vehicle v
    ON s.vehicle_id = v.vehicle_id
INNER JOIN driver dr
    ON s.driver_id = dr.driver_id
INNER JOIN warehouse w
    ON s.warehouse_id = w.warehouse_id
LEFT JOIN feedback f
    ON d.delivery_id = f.delivery_id
"""

dashboard_data = load_data(query)
df = pd.DataFrame(dashboard_data)

# Check all six filtering conditions
# 1. Date / Month
if selected_month:
    df = df[df["shipment_dt"].dt.strftime("%Y-%m").isin(selected_month)]

# 2. Delivery Status
if selected_delivery_status:
    df = df[df["status"].isin(selected_delivery_status)]

# 3. Warehouse
if selected_wh_status:
    df = df[df["warehouse_id"].isin(selected_wh_status)]

# 4. Route Type
if selected_rt_status:
    df = df[df["route_type"].isin(selected_rt_status)]

# 5. Driver
if selected_dr_sidebar:
    df = df[df["driver_id"].isin(selected_dr_sidebar)]

# 6. Vehicle Type
if selected_ve_sidebar:
    df = df[df["vehicle_type"].isin(selected_ve_sidebar)]

# Create Distance Category

df["distance_category"] = pd.cut(
    df["distance_km"],
    bins=[0, 100, 500, 1000, float("inf")],
    labels=["Short", "Medium", "Long", "Very Long"],
)
# Create Experience Category

df["experience_level"] = pd.cut(
    df["experience"],
    bins=[0, 5, 10, 15, float("inf")],
    labels=["Junior", "Mid", "Senior", "Expert"],
)

# ----------------------------------------------------------------------------------
# STEP 6: Organise the Dashboard Sections
# ----------------------------------------------------------------------------------

# 1. Create the six dashboard tabs

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
    [
        "**Business Overview**",
        "**Delivery Analysis**",
        "**Driver Performance**",
        "**Vehicle & Route Analysis**",
        "**Customer Feedback**",
        "**SQL Queries**",
    ]
)

# 2. Add the KPI section-Business Overview (TAB 1)


# --------------------------------------------------
# TAB 1: BUSINESS OVERVIEW - KPI CARDS
# --------------------------------------------------

with tab1:

    st.header("Business Overview")

    # Calculate KPI values
    total_deliveries = df["delivery_id"].nunique()
    total_shipments = df["shipment_id"].nunique()

    average_delay = df["delay_hours"].mean()
    average_rating = df["rating"].mean()

    delivery_success_rate = (
        df.loc[df["status"] == "Delivered", "shipment_id"].nunique()
        / total_shipments
        * 100
        if total_shipments > 0
        else 0
    )

    st.markdown("""
<style>

/* KPI Card Design */
div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #DCE5EA;
    border-left: 6px solid #168C8C;
    padding: 30px 28px;
    border-radius: 15px;
    min-height: 100px;
    box-shadow: 0 4px 12px rgba(30, 50, 70, 0.08);
}

/* KPI Label */
div[data-testid="stMetricLabel"] {
    font-size: 500px;
    font-weight: 2600;
    color: #40566B;
}

/* KPI Number */
div[data-testid="stMetricValue"] {
    font-size: 200px;
    font-weight: 1800;
    color: #173B57;
}

/* Space between KPI rows */
div[data-testid="stHorizontalBlock"] {
    gap: 5px;
}

</style>
""", unsafe_allow_html=True)
    
    # Display KPI cards
    # Display KPI cards – 2 columns and 3 rows

    col1, col2 = st.columns(2)

    col1.metric("Total Deliveries", f"{total_deliveries:,}")
    col2.metric("Total Shipments", f"{total_shipments:,}")

    col3, col4 = st.columns(2)

    col3.metric("Average Delay", f"{average_delay:.2f} hrs")
    col4.metric("Average Rating", f"{average_rating:.2f} / 5")

    col5, col6 = st.columns(2)

    col5.metric("Delivery Success", f"{delivery_success_rate:.2f}%")

# ------------------------------------------------------------------------------
# 3. Organise the Delivery Analysis section (TAB 2)
with tab2:
    st.header("Delivery Analysis")

    # Plot 1 Delivery Status Distribution

    st.subheader("1. Delivery Status Distribution")

    delivery_status = df["status"].value_counts().reset_index()

    delivery_status.columns = ["Delivery Status", "Total Deliveries"]

    fig1 = px.bar(
        delivery_status,
        x="Delivery Status",
        y="Total Deliveries",
        color="Delivery Status",
        title="<b>Delivery Status Distribution</b>",
        text="Total Deliveries",
    )
    
    fig1.update_layout(
        title_x=0.40,
        xaxis_title="<b>Delivery Status</b>",
        yaxis_title="<b>Total Deliveries</b>",
        showlegend=False,
        template="logitrack",
    )

    st.plotly_chart(fig1, use_container_width=True)

    # .....................................................

    # Plot 2 Average Delay by Route Type
    st.subheader("2. Average Delay by Route Type")
    route_delay = (
        df.groupby("route_type", as_index=False)
        .agg(**{"Average Delay (Hours)": ("delay_hours", "mean")})
        .round(2)
    )
    route_delay.columns = ["Route Type", "Average Delay (Hours)"]

    fig2 = px.pie(
        route_delay,
        names="Route Type",
        values="Average Delay (Hours)",
        hole=0.5,
        color="Route Type",
        title="<b>Average Delay by Route Type",
    )
    fig2.update_traces(
    textinfo="label+value",
    texttemplate="%{value:.2f} ",
    textposition="inside",
    marker=dict(
        line=dict(width=1, color="white")
    ),
    hovertemplate=(
        "Route Type: %{label}<br>"
        "Average Delay: %{value:.2f} hours"
        "<extra></extra>"
    ),
)

    fig2.update_layout(
        title_x=0.45,
        xaxis_title="<b>Route Type</b>",
        yaxis_title="<b>Average Delay (Hours)</b>",
        showlegend=False,
        template="logitrack",
    )

    st.plotly_chart(fig2, use_container_width=True)

    # .....................................................
   
    # Plot 3 Monthly Delivery Trends

    st.subheader("3. Monthly Delivery Trends")
    monthly_trends = df.copy()
    monthly_trends["Month"] = (
        monthly_trends["shipment_dt"].dt.to_period("M").astype(str)
    )
    monthly_data = (
        monthly_trends.groupby("Month").size().reset_index(name="Total Deliveries")
    )

    fig3 = px.line(
        monthly_data,
        x="Month",
        y="Total Deliveries",
        markers=True,
        title="<b>Monthly Delivery Trends</b>",
        text="Total Deliveries",
    )

    fig3.update_layout(
        title_x=0.5,
        xaxis_title="<b>Month</b>",
        yaxis_title="<b>Total Deliveries</b>",
        template="logitrack",
    )

    st.plotly_chart(fig3, use_container_width=True)

    # .....................................................
    
    # Plot 4: Delivery Status by Distance Category

    st.subheader("4. Delivery Status by Distance Category")

    distance_status = (
        df.groupby(["status", "distance_category"])
        .size()
        .reset_index(name="Total Deliveries")
    )

    distance_status.columns = ["Status", "Distance Category", "Total Deliveries"]

    distance_status = distance_status.sort_values("Status")

    fig4 = px.bar(
        distance_status,
        x="Distance Category",
        y="Total Deliveries",
        color="Status",
        pattern_shape="Status",
        barmode="stack",
        title="<b>Delivery Status by Distance Category</b>",
    )

    fig4.update_layout(
        title_x=0.5,
        template="logitrack",
        xaxis_title="<b>Distance Category</b>",
        yaxis_title="<b>Total Deliveries</b>",
    )

    st.plotly_chart(fig4, use_container_width=True, key="delay_by_warehouse")

    # .....................................................
    
    # Plot 5 Delivery Status by Driver Experience Level
    st.subheader("5. Delivery Status by Driver Experience Level")

    experience = (
        df.groupby(["status", "experience_level"])
        .size()
        .reset_index(name="Total Deliveries")
    )
    experience.columns = ["Status", "Experience Level", "Total Deliveries"]
    experience_order = ["Junior", "Mid", "Senior", "Expert"]

    fig5 = px.bar(
        experience,
        x="Experience Level",
        y="Total Deliveries",
        color="Status",
        category_orders={"Experience Level": experience_order},
        barmode="group",
        title="<b>Delivery Status by Driver Experience Level</b>",
    )

    fig5.update_layout(
        title_x=0.5,
        template="logitrack",
        xaxis_title="<b>Experience Level</b>",
        yaxis_title="<b>Total Deliveries</b>",
        showlegend=False,
    )

    st.plotly_chart(fig5, use_container_width=True)

    # Plot 6: Delay Percentage by Distance Category

    st.subheader("6. Delay Percentage by Distance Category")

    # Create delayed indicator: 1 = Delayed, 0 = Not Delayed
    df["is_delayed"] = (df["status"] == "Delayed").astype(int)

    # Calculate delay statistics
    dd = (
        df.groupby("distance_category", observed=False)
        .agg(
            Total_Deliveries=("is_delayed", "count"),
            Delayed_Deliveries=("is_delayed", "sum"),
        )
        .reset_index()
    )

    # Calculate delay percentage
    dd["Delay Percentage"] = (
        dd["Delayed_Deliveries"] / dd["Total_Deliveries"] * 100
    ).round(2)

    distance_order = ["Short", "Medium", "Long", "Very Long"]

    # Horizontal bar chart
    fig6 = px.bar(
        dd,
        x="Delay Percentage",
        y="distance_category",
        orientation="h",
        color="distance_category",
        category_orders={"distance_category": distance_order},
        text="Delay Percentage",
        title="<b>Delay Percentage by Distance Category</b>",
    )

    fig6.update_layout(
        title_x=0.45,
        template="logitrack",
        xaxis_title="<b>Delay Percentage (%)</b>",
        yaxis_title="<b>Distance Category</b>",
        showlegend=False,
    )

    st.plotly_chart(fig6, use_container_width=True)

    # Plot 7: Delay by Warehouse

    st.subheader("7. Delay by Warehouse")

    warehouse_delay = (
        df.groupby("warehouse_name")["delay_hours"]
        .mean()
        .reset_index()
        .sort_values("delay_hours", ascending=False)
    )

    fig7 = px.bar(
        warehouse_delay,
        x="warehouse_name",
        y="delay_hours",
        color="delay_hours",
        title="<b>Average Delay by Warehouse</b>",
        color_continuous_scale="Blues",
    )
    fig7.update_traces(
    texttemplate="%{value:.2f} ",
    textposition="inside",
    marker=dict(
        line=dict(width=1, color="white")
    ),
    hovertemplate=(
        "warehouse_name: %{label}<br>"
        "Average Delay: %{value:.2f} hours"
        "<extra></extra>"
    ),
)
    fig7.update_layout(
        title_x=0.35,
        template="logitrack",
        xaxis_title="<b>Warehouse</b>",
        yaxis_title="<b>Average Delay (Hours)</b>",showlegend=False
    )

    st.plotly_chart(fig7, use_container_width=True)


# ------------------------------------------------------------------------------
# 4. Organise the Delivery Analysis section (TAB 3)
with tab3:

    # Chart 1: Top 10 Drivers by Rating

    st.header("Driver Performance")
    st.subheader("1. Top 10 Drivers by Rating")

    top_drivers = (
        df.groupby(["driver_id", "driver_name"])["rating"]
        .mean()
        .reset_index()
        .sort_values("rating", ascending=False)
        .head(10)
    )

    top_drivers["Driver"] = (
        top_drivers["driver_name"]
        + " (ID: "
        + top_drivers["driver_id"].astype(str)
        + ")"
    )

    fig7 = px.bar(
        top_drivers.sort_values("rating"),
        x="rating",
        y="Driver",
        orientation="h",
        color="rating",
        text_auto=".2f",
        title="<b>Top 10 Drivers by Average Rating</b>",
        color_continuous_scale="Viridis",
    )
    fig7.update_traces(
        texttemplate="%{value:.2f} ",
        textposition="inside",
        marker=dict(
            line=dict(width=1, color="white")
        ),
        hovertemplate=(
            "Driver: %{label}<br>"
            "Average Rating: %{value:.2f} hours"
            "<extra></extra>"
        ),
    )

    fig7.update_layout(
        title_x=0.35,
        template="logitrack",showlegend=False,
        xaxis_title="<b>Average Rating</b>",
        yaxis_title="<b>Driver</b>",
    )

    st.plotly_chart(fig7, use_container_width=True)

    
# --------------------------------------------------
# Chart 2: Driver Experience vs Performance
# --------------------------------------------------

    st.subheader("2. Driver Experience vs Performance")

    # Step 1: Calculate individual driver performance
    driver_performance = (
        df.groupby(["driver_id", "driver_name", "experience"])
        .agg(
            Average_Rating=("rating", "mean"),
            Total_Deliveries=("delivery_id", "nunique"),
        )
        .reset_index()
    )

    # Step 2: Categorise driver experience
    driver_performance["Experience_Level"] = pd.cut(
        driver_performance["experience"],
        bins=[0, 5, 10, 15, float("inf")],
        labels=["Junior (1-5)", "Mid (6-10)",
                "Senior (11-15)", "Expert (Above 15)"]
    )

    # Step 3: Summarise performance by experience level
    experience_summary = (
        driver_performance.groupby("Experience_Level", observed=False)
        .agg(
            Average_Rating=("Average_Rating", "mean"),
            Total_Drivers=("driver_id", "nunique"),
            Total_Deliveries=("Total_Deliveries", "sum"),
        )
        .reset_index()
    )

    # Step 4: Create bar chart
    fig8 = px.bar(
    experience_summary,
    x="Experience_Level",
    y="Average_Rating",
    text="Average_Rating",
    hover_data=["Total_Drivers", "Total_Deliveries"],
    title="<b>Average Customer Rating by Driver Experience Level</b>",
    color_discrete_sequence=["#6D850B"],
)

    # Step 5: Improve chart appearance
    fig8.update_traces(
        texttemplate="%{y:.2f}",
        textposition="outside",
        marker_line_color="white",
        marker_line_width=1,
        hovertemplate=(
            "Experience Level: %{x}<br>"
            "Average Rating: %{y:.2f}<br>"
            "<extra></extra>"
        ),
    )

    fig8.update_layout(
        template="logitrack",
        title_x=0.3,
        xaxis_title="<b>Driver Experience Level</b>",
        yaxis_title="<b>Average Customer Rating</b>",
        yaxis=dict(range=[0, 5]),
        showlegend=False,
        height=480,
        font=dict(size=14),
    )

    st.plotly_chart(fig8, use_container_width=True)


# --------------------------------------------------
# Chart 3: Driver Workload Distribution
# --------------------------------------------------

    st.subheader("3. Driver Workload Distribution")

    # Step 1: Calculate total deliveries per driver
    driver_workload = (
        df.groupby("driver_name")["delivery_id"]
        .nunique()
        .reset_index(name="Total Deliveries")
        .sort_values("Total Deliveries", ascending=False)
    )

    # Step 2: Select Top 10 drivers
    top_10_workload = driver_workload.head(10).copy()

    # Step 3: Create horizontal bar chart
    fig9 = px.bar(
        top_10_workload,
        x="Total Deliveries",
        y="driver_name",
        color="Total Deliveries",
        title="<b>Top 10 Drivers by Delivery Workload</b>",
        hover_data={
            "driver_name": True,
            "Total Deliveries": True
        }
    )

    # Step 4: Improve chart appearance
    fig9.update_traces(
        textposition="outside",
        textfont=dict(size=13, color="#17562B"),
        marker_line_color="#FFFFFF",
        marker_line_width=1,
    )

    fig9.update_layout(
        template="logitrack",
        title_x=0.35,
        xaxis_title="<b>Total Deliveries</b>",
        yaxis_title="<b>Driver Name</b>",
        yaxis=dict(autorange="reversed"),
        showlegend=False,
        height=500,
        font=dict(size=14),
        margin=dict(l=120, r=50, t=70, b=50),
    )

    # Step 5: Display chart
    st.plotly_chart(fig9, use_container_width=True)

# ------------------------------------------------------------------------------
# 4. Organise the Vehicle section (TAB 4)
with tab4:
    # Chart 1: Vehicle Utilization

    st.header("Vehicle and Route Analysis")
    st.subheader("1. Vehicle Utilization")

    vehicle_data = df.dropna(subset=["weight_kg", "capacity_kg", "vehicle_type"]).copy()

    vehicle_data = vehicle_data[vehicle_data["capacity_kg"] > 0]

    vehicle_data["utilization"] = (
        vehicle_data["weight_kg"] / vehicle_data["capacity_kg"] * 100
    )

    vehicle_utilization = (
        vehicle_data.groupby("vehicle_type")
        .agg(
            Total_Load=("weight_kg", "sum"),
            Total_Capacity=("capacity_kg", "sum"),
            Total_Shipments=("shipment_id", "nunique"),
        )
        .reset_index()
    )

    vehicle_utilization["Utilization (%)"] = (
        vehicle_utilization["Total_Load"] / vehicle_utilization["Total_Capacity"] * 100
    ).round(2)

    fig10 = px.bar(
        vehicle_utilization,
        x="vehicle_type",
        y="Utilization (%)",
        color="vehicle_type",
        text_auto=".2f",
        hover_data=["Total_Load", "Total_Capacity", "Total_Shipments"],
        title="<b>Vehicle Utilization by Vehicle Type</b>",
        color_discrete_sequence=px.colors.qualitative.Set2,
    )

    fig10.update_layout(
        title_x=0.35,
        template="logitrack",
        xaxis_title="<b>Vehicle Type</b>",
        yaxis_title="<b>Utilization (%)</b>",
        showlegend=False,
        hovermode="x unified",
    )

    st.plotly_chart(
        fig10, use_container_width=True, key="vehicle_utilization_interactive"
    )

    # Chart 2: Route Performance Comparison

    st.subheader("2. Route Performance Comparison")

    route_performance = (
        df.groupby("route_type")
        .agg(
            Total_Deliveries=("delivery_id", "nunique"),
            Delivered=("status", lambda x: (x == "Delivered").sum()),
            Average_Delay=("delay_hours", "mean"),
        )
        .reset_index()
    )

    route_performance["Success Rate"] = (
        route_performance["Delivered"] / route_performance["Total_Deliveries"] * 100
    ).round(2)

    route_comparison = route_performance.melt(
        id_vars="route_type",
        value_vars=["Success Rate", "Average_Delay"],
        var_name="Performance Metric",
        value_name="Value",
    )

    fig11 = px.bar(
        route_comparison,
        x="route_type",
        y="Value",
        color="Performance Metric",
        barmode="group",
        title="<b>Route Performance Comparison</b>",
        text_auto=".2f",
        color_discrete_sequence=["#2878B5", "#F39C35"],
    )

    fig11.update_layout(
        title_x=0.35,
        template="logitrack",
        xaxis_title="<b>Route Type</b>",
        yaxis_title="<b>Value</b>",
        legend_title="Performance Metric",
    )

    st.plotly_chart(fig11, use_container_width=True, key="route_performance_comparison")

    st.caption("***Success Rate is expressed in %. " \
    "Average Delay is expressed in hours.***")

    st.dataframe(route_performance.round(2), use_container_width=True, hide_index=True)

    # Chart 3: Distance vs Delay Analysis

    st.subheader("3. Distance vs Delay Analysis")

    distance_delay = df.dropna(subset=["distance_km", "delay_hours"]).copy()

    fig12 = px.scatter(
        distance_delay,
        x="distance_km",
        y="delay_hours",
        color="route_type",
        hover_data=["status", "vehicle_type", "driver_name"],
        title="<b>Distance vs Delivery Delay</b>",
        opacity=0.65,
        trendline="ols",
        color_discrete_sequence=px.colors.qualitative.Set2,
    )

    fig12.update_layout(
        title_x=0.35,
        template="logitrack",
        xaxis_title="<b>Distance (KM)</b>",
        yaxis_title="<b>Delay (Hours)</b>",
        legend_title="Route Type",
    )

    st.plotly_chart(fig12, use_container_width=True, key="distance_delay_scatter")

# ------------------------------------------------------------------------------
# 5. Organise the Rating Distribution section (TAB 5)
with tab5:
    # Chart 1: Rating Distribution

    st.header("Customer Feedback")
    st.subheader("1. Customer Rating Distribution")

    rating_data = df.dropna(subset=["rating"]).copy()

    fig13 = px.histogram(
        rating_data,
        x="rating",
        nbins=10,
        color_discrete_sequence=["#61AB75"],
        title="<b>Distribution of Customer Ratings</b>",
        text_auto=True,
    )

    fig13.update_layout(
        title_x=0.35,
        template="logitrack",
        xaxis_title="<b>Customer Rating</b>",
        yaxis_title="<b>Number of Ratings</b>",
        bargap=0.1,
    )

    st.plotly_chart(fig13, use_container_width=True, key="customer_rating_distribution")

    # Chart 2: Rating by Delivery Status

    st.subheader("2. Customer Rating by Delivery Status")

    rating_status = df.dropna(subset=["rating", "status"]).copy()

    fig14 = px.box(
        rating_status,
        x="status",
        y="rating",
        color="status",
        points="all",
        title="<b>Customer Rating by Delivery Status</b>",
        color_discrete_sequence=px.colors.qualitative.Set2,
    )

    fig14.update_layout(
        title_x=0.35,
        template="logitrack",
        xaxis_title="<b>Delivery Status</b>",
        yaxis_title="<b>Customer Rating</b>",
        showlegend=False,
    )

    st.plotly_chart(fig14, use_container_width=True, key="rating_by_delivery_status")

    # Chart 3: Rating Trends Over Time

    st.subheader("3. Customer Rating Trends Over Time")

    rating_trends = df.dropna(subset=["rating", "shipment_dt"]).copy()

    rating_trends["Month"] = rating_trends["shipment_dt"].dt.to_period("M").astype(str)

    monthly_rating = rating_trends.groupby("Month")["rating"].mean().reset_index()

    monthly_rating["rating"] = monthly_rating["rating"].round(2)

    fig15 = px.line(
        monthly_rating,
        x="Month",
        y="rating",
        markers=True,
        title="<b>Monthly Average Customer Rating Trend</b>",
        color_discrete_sequence=["#2878B5"],
    )

    fig15.update_traces(
        line=dict(width=3),
        marker=dict(size=8),
        hovertemplate=("Month: %{x}<br>" "Average Rating: %{y:.2f}" "<extra></extra>"),
    )

    fig15.update_layout(
        title_x=0.35,
        template="logitrack",
        xaxis_title="<b>Month</b>",
        yaxis_title="<b>Average Customer Rating</b>",
        yaxis=dict(range=[3, 5]),
    )

    st.plotly_chart(
        fig15, use_container_width=True, key="monthly_customer_rating_trend"
    )
# ------------------------------------------------------------------------------
# TAB 6: SQL QUERIES

def display_professional_table(df):

    styled_table = (
        df.style.hide(axis="index")
        .format(precision=2)
        .set_table_styles(
            [
                {
                    "selector": "th",
                    "props": [
                        ("background-color", "#14283F"),
                        ("color", "#FFFFFF"),
                        ("font-weight", "bold"),
                        ("font-size", "16px"),
                        ("padding", "15px"),
                        ("text-align", "left"),
                        ("white-space", "nowrap"),
                    ],
                },
                {
                    "selector": "td",
                    "props": [
                        ("font-size", "16px"),
                        ("padding", "14px"),
                        ("color", "#24384D"),
                        ("border-bottom", "1px solid #DCE5ED"),
                        ("white-space", "nowrap"),
                    ],
                },
                {
                    "selector": "tbody tr:nth-child(even)",
                    "props": [("background-color", "#F0F5F9")],
                },
                {
                    "selector": "tbody tr:hover",
                    "props": [("background-color", "#DDF2EF")],
                },
            ]
        )
    )

    # Highlight maximum values with white text
    numeric_columns = df.select_dtypes(include="number").columns.tolist()

    if numeric_columns:
        styled_table = styled_table.highlight_max(
            axis=0,
            subset=numeric_columns,
            props=("background-color: #087F8C;" "color: #FFFFFF;" "font-weight: bold;"),
        )

    st.dataframe(styled_table, use_container_width=True, hide_index=True)


with tab6:

    sql_queries = {
        # Q1. Overall Delivery Performance
        "1. Overall Delivery Performance": """
        SELECT
            COUNT(s.shipment_id) AS `Total Shipment`,
            COUNT(d.delivery_id) AS `Total Delivery`,
            SUM(CASE WHEN d.status = 'Delivered' THEN 1 ELSE 0 END) AS `Delivered Shipments`,
            SUM(CASE WHEN d.status = 'Delayed' THEN 1 ELSE 0 END) AS `Delayed Shipments`,
            SUM(CASE WHEN d.status = 'Cancelled' THEN 1 ELSE 0 END) AS `Cancelled Shipments`,
            SUM(CASE WHEN d.status = 'In-Transit' THEN 1 ELSE 0 END) AS `In-Transit Shipments`,
            ROUND(
                SUM(CASE WHEN d.status = 'Delivered' THEN 1 ELSE 0 END)
                * 100.0 / NULLIF(COUNT(s.shipment_id), 0), 2
            ) AS `Percentage of Delivered Shipments (%)`,
            ROUND(
                AVG(CASE WHEN d.status = 'Delayed' THEN d.delay_hours END), 2
            ) AS `Average Delayed Hours`
        FROM shipping AS s
        LEFT JOIN delivery AS d
            ON s.shipment_id = d.shipment_id;
        """,
        # Q2. Average Delay by Route Type
        "2. Average Delay by Route Type": """
        SELECT
            r.route_type AS `Route Type`,
            COUNT(s.shipment_id) AS `Total Shipments`,
            ROUND(AVG(d.delay_hours), 2) AS `Average Delay Hours`
        FROM shipping AS s
        INNER JOIN delivery AS d
            ON s.shipment_id = d.shipment_id
        INNER JOIN route AS r
            ON s.route_id = r.route_id
        WHERE d.status = 'Delayed'
        GROUP BY r.route_type
        ORDER BY `Average Delay Hours` DESC;
        """,
        # Q3. Top Performing Drivers
        "3. Top Performing Drivers": """
        SELECT
            dr.driver_id AS `Driver ID`,
            dr.name AS `Driver name`,
            dr.experience AS `Driver Experience`,
            dr.rating AS `Driver Rating`,
            COUNT(DISTINCT s.shipment_id) AS `Total Shipments`,
            SUM(CASE WHEN d.status = 'Delivered' THEN 1 ELSE 0 END) AS `Delivered Shipments`,
            SUM(CASE WHEN d.status = 'Delayed' THEN 1 ELSE 0 END) AS `Delayed Shipments`
        FROM driver AS dr
        INNER JOIN shipping AS s
            ON dr.driver_id = s.driver_id
        INNER JOIN delivery AS d
            ON s.shipment_id = d.shipment_id
        GROUP BY dr.driver_id, dr.name, dr.experience, dr.rating
        ORDER BY dr.rating DESC, `Delivered Shipments` DESC
        LIMIT 10;
        """,
        # Q4. Delivery Performance by Warehouse
        "4. Delivery Performance by Warehouse": """
        SELECT
            w.warehouse_id AS `WH ID`,
            w.name AS `WH Name`,
            w.city AS `WH City`,
            w.state AS `WH state`,
            COUNT(DISTINCT s.shipment_id) AS `Total Shipment`,
            SUM(CASE WHEN d.status = 'Delivered' THEN 1 ELSE 0 END) AS `Delivered Shipments`,
            SUM(CASE WHEN d.status = 'Delayed' THEN 1 ELSE 0 END) AS `Delayed Shipments`,
            ROUND(
                SUM(CASE WHEN d.status = 'Delivered' THEN 1 ELSE 0 END)
                * 100.0 / NULLIF(COUNT(DISTINCT s.shipment_id), 0), 2
            ) AS `Success Rate of Delivery (%)`
        FROM warehouse AS w
        INNER JOIN shipping AS s
            ON w.warehouse_id = s.warehouse_id
        INNER JOIN delivery AS d
            ON s.shipment_id = d.shipment_id
        GROUP BY w.warehouse_id, w.name, w.city, w.state
        ORDER BY `Success Rate of Delivery (%)` DESC;
        """,
        # Q5. Monthly Delivery Trends
        "5. Monthly Delivery Trends": """
        SELECT
            YEAR(d.actual_dt) AS `Delivery Year`,
            MONTH(d.actual_dt) AS `Delivery MONTH`,
            MONTHNAME(d.actual_dt) AS `Delivery MONTH NAME`,
            COUNT(d.delivery_id) AS `Total Shipment`,
            SUM(CASE WHEN d.status = 'Delivered' THEN 1 ELSE 0 END) AS `Delivered Shipments`,
            SUM(CASE WHEN d.status = 'Delayed' THEN 1 ELSE 0 END) AS `Delayed Shipments`,
            ROUND(
                SUM(CASE WHEN d.status = 'Delivered' THEN 1 ELSE 0 END)
                * 100.0 / NULLIF(COUNT(DISTINCT d.delivery_id), 0), 2
            ) AS `Success Rate of Delivery (%)`
        FROM delivery AS d
        WHERE d.delay_hours <= 10
        GROUP BY YEAR(actual_dt), MONTH(actual_dt), MONTHNAME(actual_dt)
        ORDER BY `Delivery year` ASC, `Delivery month` ASC;
        """,
        # Q6. Vehicle Utilization
        "6. Vehicle Utilization": """
        SELECT
            v.vehicle_id,
            v.vehicle_type,
            v.capacity_kg,
            v.fuel_type,
            v.status AS vehicle_status,
            COUNT(s.shipment_id) AS total_shipments,
            COALESCE(SUM(s.weight_kg), 0) AS total_shipment_weight_kg,
            ROUND(AVG(s.weight_kg), 2) AS average_shipment_weight_kg,
            ROUND(
                AVG(s.weight_kg) * 100.0 / NULLIF(v.capacity_kg, 0), 2
            ) AS capacity_utilization_percentage
        FROM vehicle AS v
        LEFT JOIN shipping AS s
            ON v.vehicle_id = s.vehicle_id
        GROUP BY v.vehicle_id, v.vehicle_type, v.capacity_kg, v.fuel_type, v.status
        ORDER BY total_shipments DESC;
        """,
        # Q7. Customer Rating by Delivery Status
        "7. Customer Rating by Delivery Status": """
        SELECT
            d.status AS `Delivery Status`,
            COUNT(d.shipment_id) AS `Total Shipments`,
            MIN(f.rating) AS `Minimum Rating`,
            MAX(f.rating) AS `Maximum Rating`,
            ROUND(AVG(f.rating), 2) AS `Average Rating`
        FROM delivery AS d
        LEFT JOIN feedback AS f
            ON d.delivery_id = f.delivery_id
        GROUP BY d.status
        ORDER BY `Average Rating` DESC;
        """,
        # Q8. Delay Analysis by Distance Category
        "8. Delay Analysis by Distance Category": """
        WITH delivery_analysis AS (
            SELECT
                r.distance_km AS `Route Ditance(km)`,
                r.route_type AS `Route Type`,
                s.shipment_id AS `Shipment ID`,
                d.status AS `Delivery Status`,
                d.delay_hours AS `Delivery Hours`,
                CASE
                    WHEN r.distance_km <= 683 THEN 'Short'
                    WHEN r.distance_km <= 1116 THEN 'Medium'
                    WHEN r.distance_km <= 1683 THEN 'Long'
                    ELSE 'Very Long'
                END AS `Distance Category`
            FROM route AS r
            INNER JOIN shipping AS s
                ON r.route_id = s.route_id
            INNER JOIN delivery AS d
                ON s.shipment_id = d.shipment_id
        )
        SELECT
            `Distance Category`,
            COUNT(`Shipment ID`) AS `Total Shipments`,
            SUM(CASE WHEN `Delivery Status` = 'Delayed' THEN 1 ELSE 0 END)
                AS `Delayed Shipments`,
            ROUND(AVG(`Delivery Hours`), 2) AS `Avg Delay Hours`,
            (
                SUM(CASE WHEN `Delivery Status` = 'Delayed' THEN 1 ELSE 0 END)
                * 100 / COUNT(`Shipment ID`)
            ) AS `% of Delayed Shipments`
        FROM delivery_analysis
        GROUP BY `Distance Category`
        ORDER BY `% of Delayed Shipments` DESC;
        """,
        # Q9. Driver Performance by Experience Level
        "9. Driver Performance by Experience Level": """
        WITH driver_analysis AS (
            SELECT
                dr.driver_id AS `Driver ID`,
                dr.experience AS `Driver Experience`,
                dr.rating AS `Driver Rating`,
                s.shipment_id AS `Shipment ID`,
                d.status AS `Delivery Status`,
                d.delay_hours AS `Delay Hours`,
                CASE
                    WHEN dr.experience <= 5 THEN 'Junior Level (1-5 Yrs)'
                    WHEN dr.experience <= 10 THEN 'Mid Level (6-10 Yrs)'
                    WHEN dr.experience <= 15 THEN 'Senior Level (11-15 Yrs)'
                    ELSE 'Expert (> 15 Yrs)'
                END AS `Experience Category`
            FROM driver AS dr
            LEFT JOIN shipping AS s
                ON s.driver_id = dr.driver_id
            LEFT JOIN delivery AS d
                ON s.shipment_id = d.shipment_id
        )
        SELECT
            `Experience Category`,
            COUNT(`Shipment ID`) AS `Toptal Shipments`,
            ROUND(AVG(`Driver Rating`), 2) AS `Average Driver Rating`,
            ROUND(AVG(`Delay Hours`), 2) AS `Average Delay Hours`,
            SUM(CASE WHEN `Delivery Status` = 'Delivered' THEN 1 ELSE 0 END)
                AS `Delivered Status of Driver`
        FROM driver_analysis
        WHERE `Driver Rating` > 0
        GROUP BY `Experience Category`
        ORDER BY `Experience Category`;
        """,
        # Q10. Day-of-Week Delivery Performance
        "10. Day-of-Week Delivery Performance": """
        SELECT
            DAYNAME(d.actual_dt) AS `Delivery Day`,
            COUNT(d.delivery_id) AS `Total Shipments`,
            SUM(CASE WHEN d.status = 'Delivered' THEN 1 ELSE 0 END) AS `Delivered Shipments`,
            SUM(CASE WHEN d.status = 'Delayed' THEN 1 ELSE 0 END) AS `Delayed Shipments`,
            ROUND(AVG(d.delay_hours), 2) AS `Average Delay Hours`,
            ROUND(
                SUM(CASE WHEN d.status = 'Delivered' THEN 1 ELSE 0 END)
                * 100.0 / COUNT(d.delivery_id), 2
            ) AS `Delivery Success Rate (%)`
        FROM delivery AS d
        WHERE d.actual_dt IS NOT NULL
        GROUP BY DAYNAME(d.actual_dt)
        ORDER BY MIN(WEEKDAY(d.actual_dt));
        """,
        # Q11. Shipment Priority Analysis
        "11. Shipment Priority Analysis": """
        SELECT
            s.priority AS `Shipment Priority`,
            COUNT(s.shipment_id) AS `Total Shipments`,
            SUM(CASE WHEN d.status = 'Delivered' THEN 1 ELSE 0 END) AS `Delivered Shipments`,
            SUM(CASE WHEN d.status = 'Delayed' THEN 1 ELSE 0 END) AS `Delayed Shipments`,
            ROUND(AVG(d.delay_hours), 2) AS `Average Delay Hours`,
            ROUND(
                SUM(CASE WHEN d.status = 'Delivered' THEN 1 ELSE 0 END)
                * 100.0 / COUNT(s.shipment_id), 2
            ) AS `Delivery Success Rate (%)`
        FROM shipping AS s
        INNER JOIN delivery AS d
            ON s.shipment_id = d.shipment_id
        GROUP BY s.priority
        ORDER BY `Delivery Success Rate (%)` DESC;
        """,
        # Q12. Delivery Performance by Vehicle Type
        "12. Delivery Performance by Vehicle Type": """
        SELECT
            v.vehicle_type AS `Vehicle Type`,
            COUNT(s.shipment_id) AS `Total Shipments`,
            SUM(CASE WHEN d.status = 'Delivered' THEN 1 ELSE 0 END) AS `Delivered Shipments`,
            SUM(CASE WHEN d.status = 'Delayed' THEN 1 ELSE 0 END) AS `Delayed Shipments`,
            ROUND(AVG(d.delay_hours), 2) AS `Average Delay Hours`,
            ROUND(
                SUM(CASE WHEN d.status = 'Delivered' THEN 1 ELSE 0 END)
                * 100.0 / COUNT(s.shipment_id), 2
            ) AS `Delivery Success Rate (%)`
        FROM shipping AS s
        INNER JOIN delivery AS d
            ON s.shipment_id = d.shipment_id
        INNER JOIN vehicle AS v
            ON s.vehicle_id = v.vehicle_id
        GROUP BY v.vehicle_type
        ORDER BY `Delivery Success Rate (%)` DESC;
        """,
        # Q13. Customer Feedback and Delivery Status
        "13. Customer Feedback and Delivery Status": """
        SELECT
            d.status AS `Delivery Status`,
            COUNT(f.delivery_id) AS `Total Feedback`,
            ROUND(AVG(d.delay_hours), 2) AS `Average Delay Hours`,
            ROUND(AVG(f.rating), 2) AS `Average Customer Rating`,
            MIN(f.rating) AS `Lowest Customer Rating`,
            MAX(f.rating) AS `Highest Customer Rating`
        FROM delivery AS d
        INNER JOIN feedback AS f
            ON d.delivery_id = f.delivery_id
        GROUP BY d.status
        ORDER BY `Average Customer Rating` DESC;
        """,
    }

    selected_query = st.selectbox("Select SQL Questions", list(sql_queries.keys()))

    query_result = run_sql_query(sql_queries[selected_query])

    st.subheader("SQL Query Output")
    display_professional_table(query_result)

    business_insights = {
        "1. Overall Delivery Performance": {
            "Observation": """
            - Total shipments: 3,000.
            - Delivered shipments: 2,232 (74.40%).
            - Delayed shipments: 480.
            - Cancelled shipments: 141.
            - In-transit shipments: 147.
            - Average delay among delayed deliveries: 25.39 hours.
            """,
            "Interpretation": """
            Delivery success is 74.40%, indicating opportunities
            to improve delivery reliability. The average delay
            among delayed deliveries is considerable.
            """,
            "Business Impact": """
            Delivery delays can affect customer satisfaction,
            operational efficiency and company reputation.
            """,
            "Recommendations": [
                "Investigate the main causes of delivery delays.",
                "Monitor delayed shipments regularly.",
                "Improve delivery planning and scheduling.",
                "Identify the reasons for shipment cancellations.",
                "Establish measurable delivery success targets.",
            ],
        },
        "2. Average Delay by Route Type": {
            "Observation": """
            - Express routes have the highest average delay: 26.60 hours.
            - Standard routes have the highest delayed shipment count: 273.
            - Economy routes have an average delay of 25.84 hours.
            - Standard routes have an average delay of 24.78 hours.
            """,
            "Interpretation": """
            Express routes experience higher average delays,
            while Standard routes contribute the largest
            number of delayed shipments.
            """,
            "Business Impact": """
            Customers selecting faster delivery services may
            not receive the expected delivery experience.
            """,
            "Recommendations": [
                "Investigate delays affecting Express routes.",
                "Examine route distance, traffic and scheduling conditions.",
                "Monitor Standard routes due to their higher delay volume.",
                "Review whether delivery promises match actual route performance.",
            ],
        },
        "3. Top Performing Drivers": {
            "Observation": """
            - Rohan Shah has the highest driver rating of 4.87.
            - Ganesh Rao has a rating of 4.76.
            - Amit Kumar has a rating of 4.69.
            - Top-rated drivers have different experience levels and workloads.
            """,
            "Interpretation": """
            Driver experience alone does not determine performance.
            Ratings, delivery counts and delayed shipments should
            be evaluated together.
            """,
            "Business Impact": """
            Identifying high-performing drivers can help improve
            service quality and develop effective driver training programmes.
            """,
            "Recommendations": [
                "Recognize consistently high-performing drivers.",
                "Study the practices followed by successful drivers.",
                "Provide targeted training to drivers who need improvement.",
                "Evaluate drivers using ratings, delivery success and workload together.",
            ],
        },
        "4. Delivery Performance by Warehouse": {
            "Observation": """
            - Warehouse_2, Delhi has the highest success rate: 77.98%.
            - Warehouse_9, Jaipur has the lowest success rate: 67.05%.
            - Delivery performance varies across warehouses.
            """,
            "Interpretation": """
            Warehouse-level delivery performance is not uniform.
            Warehouse_9 requires further investigation to understand
            the reasons for its lower success rate.
            """,
            "Business Impact": """
            Poor warehouse performance can affect delivery reliability,
            resource utilization and customer satisfaction.
            """,
            "Recommendations": [
                "Investigate the operational processes at Warehouse_9.",
                "Compare warehouse staffing and dispatch planning.",
                "Study the practices of high-performing warehouses.",
                "Monitor warehouse delivery success rates regularly.",
            ],
        },
        "5. Monthly Delivery Trends": {
            "Observation": """
            - Highest monthly success rate: 90.10% in September 2025.
            - Lowest monthly success rate: 77.01% in December 2024.
            - Delivery performance changes from month to month.
            - January 2026 contains only 5 shipments in the analysis.
            """,
            "Interpretation": """
            Monthly delivery performance varies. Some months
            achieve better delivery success than others.
            January 2026 has a much smaller sample size.
            """,
            "Business Impact": """
            Monthly performance analysis helps the company identify
            periods requiring additional resources and improvements.
            """,
            "Recommendations": [
                "Investigate months with lower delivery success.",
                "Plan staffing and vehicle availability based on demand.",
                "Monitor monthly delivery trends.",
                "Check seasonal and operational factors contributing to delays.",
                "Consider sample size when comparing monthly performance.",
            ],
        },
        "6. Vehicle Utilization": {
            "Observation": """
            - Vehicle_3 (Bike) has the highest displayed utilization: 60.69%.
            - Vehicle_7 (Bike) has utilization of 59.63%.
            - Vehicle utilization varies across vehicles.
            """,
            "Interpretation": """
            Some vehicles carry a higher proportion of their
            available capacity than others. This indicates
            opportunities to improve shipment allocation.
            """,
            "Business Impact": """
            Better vehicle utilization can reduce unused capacity
            and improve transportation efficiency.
            """,
            "Recommendations": [
                "Review vehicle allocation and shipment planning.",
                "Group compatible shipments where practical.",
                "Investigate vehicles with consistently low utilization.",
                "Avoid overloading vehicles beyond their capacity.",
                "Match vehicles with suitable shipment weights.",
            ],
        },
        "7. Customer Rating by Delivery Status": {
            "Observation": """
            - Delivered shipments have the highest average rating: 4.35.
            - Delayed shipments have an average rating of 2.91.
            - In-transit shipments have an average rating of 2.02.
            - Cancelled shipments have the lowest average rating: 1.91.
            """,
            "Interpretation": """
            Delivery status appears to be associated with customer
            satisfaction. Customers generally provide higher ratings
            for delivered shipments than delayed or cancelled shipments.
            """,
            "Business Impact": """
            Poor delivery experiences may reduce customer satisfaction
            and affect customer retention.
            """,
            "Recommendations": [
                "Improve delivery reliability.",
                "Inform customers proactively about delays.",
                "Investigate reasons for cancellations.",
                "Follow up with customers reporting poor experiences.",
                "Monitor customer ratings by delivery status.",
            ],
        },
        "8. Delay Analysis by Distance Category": {
            "Observation": """
            - Short-distance shipments have the highest average delay: 6.73 hours.
            - Short-distance shipments have the highest delayed percentage: 16.71%.
            - Very Long distance shipments have the lowest average delay: 5.82 hours.
            - Very Long distance shipments have a delayed percentage of 14.80%.
            """,
            "Interpretation": """
            Longer distances do not necessarily result in higher delays.
            Short-distance deliveries may be affected by local traffic,
            dispatch processes or scheduling.
            """,
            "Business Impact": """
            The company should not assume that only long-distance
            routes require delay-reduction measures.
            """,
            "Recommendations": [
                "Investigate short-distance delivery delays.",
                "Review local traffic and dispatch conditions.",
                "Compare actual travel time with planned delivery time.",
                "Identify operational bottlenecks in each distance category.",
            ],
        },
        "9. Driver Performance by Experience Level": {
            "Observation": """
            - Expert drivers have the highest average rating: 4.29.
            - Senior drivers have an average rating of 4.19.
            - Mid-level drivers have an average rating of 3.90.
            - Junior drivers have the lowest average rating: 3.66.
            """,
            "Interpretation": """
            Driver experience may be associated with customer ratings.
            However, workload, routes and vehicle conditions may
            also influence performance.
            """,
            "Business Impact": """
            Understanding performance by experience level can help
            the company design suitable training and mentoring programmes.
            """,
            "Recommendations": [
                "Provide additional training to junior drivers.",
                "Introduce mentoring by experienced drivers.",
                "Monitor ratings and delivery performance by experience group.",
                "Evaluate performance using more than experience alone.",
            ],
        },
        "10. Day-of-Week Delivery Performance": {
            "Observation": """
            - Saturday has the highest success rate: 77.71%.
            - Saturday has the lowest average delay: 5.36 hours.
            - Friday has the lowest success rate: 71.78%.
            - Friday has the highest average delay: 7.51 hours.
            """,
            "Interpretation": """
            Delivery performance differs across weekdays.
            Friday may require further investigation to identify
            operational bottlenecks.
            """,
            "Business Impact": """
            Day-wise analysis can help the company plan driver
            availability, dispatch schedules and vehicle allocation.
            """,
            "Recommendations": [
                "Investigate Friday delivery delays.",
                "Review staffing and vehicle availability by weekday.",
                "Study the operational practices contributing to Saturday's performance.",
                "Monitor day-wise delivery performance regularly.",
            ],
        },
        "11. Shipment Priority Analysis": {
            "Observation": """
            - Medium-priority shipments have the highest success rate: 75.23%.
            - High-priority shipments have a success rate of 74.88%.
            - Low-priority shipments have the lowest success rate: 71.23%.
            - Low-priority shipments have the highest average delay: 7.02 hours.
            """,
            "Interpretation": """
            Low-priority shipments may be receiving less favourable
            scheduling or resource allocation. Further investigation
            is required before concluding that priority causes delays.
            """,
            "Business Impact": """
            Poor performance in low-priority shipments can affect
            overall delivery reliability and customer experience.
            """,
            "Recommendations": [
                "Review scheduling practices for low-priority shipments.",
                "Ensure low priority does not result in unnecessary delays.",
                "Monitor delivery performance across all priority categories.",
                "Review resource allocation for different shipment priorities.",
            ],
        },
        "12. Delivery Performance by Vehicle Type": {
            "Observation": """
            - Bikes have the highest success rate: 76.88%.
            - Bikes have the lowest average delay: 5.94 hours.
            - Trucks account for the largest shipment volume: 1,459.
            - Trucks have the highest average delay: 6.78 hours.
            """,
            "Interpretation": """
            Vehicle type may be associated with delivery performance.
            Shipment weight, route distance and delivery conditions
            should also be considered.
            """,
            "Business Impact": """
            Vehicle selection and allocation can influence
            delivery efficiency and customer satisfaction.
            """,
            "Recommendations": [
                "Review truck route planning and loading practices.",
                "Match vehicle type with shipment weight and route requirements.",
                "Investigate factors contributing to better bike delivery performance.",
                "Monitor vehicle-type performance regularly.",
            ],
        },
        "13. Customer Feedback and Delivery Status": {
            "Observation": """
            - Delivered shipments have the highest average rating: 4.35.
            - Delayed shipments have an average rating of 2.91.
            - Cancelled shipments have the lowest average rating: 1.91.
            - In-transit shipments have an average rating of 2.02.
            """,
            "Interpretation": """
            Customer satisfaction is lower for delayed and cancelled
            deliveries. Zero average delay for in-transit and cancelled
            shipments does not prove that no delays occurred. It may
            reflect how delay values are recorded.
            """,
            "Business Impact": """
            Poor delivery experiences can reduce customer confidence
            and satisfaction.
            """,
            "Recommendations": [
                "Improve communication about delayed shipments.",
                "Investigate cancellation reasons.",
                "Collect customer feedback consistently.",
                "Review delay calculations and missing or zero values.",
                "Validate feedback records before making business decisions.",
            ],
        },
    }

    st.divider()

    st.subheader("Business Insights")

    insight = business_insights[selected_query]

    with st.container(border=True):
        st.markdown("### 1. Observation")
        st.markdown(insight["Observation"])

    with st.container(border=True):
        st.markdown("### 2. Interpretation")
        st.markdown(insight["Interpretation"])

    with st.container(border=True):
        st.markdown("### 3. Business Impact")
        st.markdown(insight["Business Impact"])

    with st.container(border=True):
        st.markdown("### 4. Recommendations")

        for recommendation in insight["Recommendations"]:
            st.markdown(f"- {recommendation}")
