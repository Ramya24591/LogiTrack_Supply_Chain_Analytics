# 1. Import libraries
import os
import streamlit as st
import mysql.connector
from dotenv import load_dotenv

# 2. Load environment variables
load_dotenv()

# 3. Page configuration
st.set_page_config(
    page_title="LogiTrack Analytics Dashboard",
    page_icon="🚚",
    layout="wide"
)

# 4. Dashboard title
st.title("LogiTrack – Supply Chain Analytics")

st.subheader("Welcome to the Logistics Performance Dashboard")

st.write(
    "This dashboard provides insights into shipment performance, "
    "delivery efficiency, driver performance, vehicle utilization "
    "and customer feedback."
)

# 5. MySQL connection function
def get_connection():

    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return connection


# 6. Test MySQL connection
try:
    connection = get_connection()

    if connection.is_connected():
        st.success("MySQL Database Connected Successfully!")

    connection.close()

except Exception as e:
    st.error(f"Database Connection Failed: {e}")

    # Function to retrieve data from MySQL
def load_data(query):

    connection = get_connection()

    cursor = connection.cursor(dictionary=True)

    cursor.execute(query)

    data = cursor.fetchall()

    cursor.close()
    connection.close()

    return data

# Step 3: Verify all seven MySQL tables

st.header("Database Table Verification")

tables = [
    "warehouse",
    "driver",
    "vehicle",
    "route",
    "shipping",
    "delivery",
    "feedback"
]

for table in tables:

    query = f"SELECT COUNT(*) AS total_records FROM {table}"

    result = load_data(query)

    st.write(
        f"{table.capitalize()}: "
        f"{result[0]['total_records']} records"
    )

# Step 4: Sidebar Filters

st.sidebar.title("Dashboard Filters")

# Delivery Status Filter
status_options = load_data(
    "SELECT DISTINCT status FROM delivery ORDER BY status"
)

status_list = ["All"]

status_list.extend(
    [row["status"] for row in status_options if row["status"] is not None]
)

selected_status = st.sidebar.selectbox(
    "Select Delivery Status",
    status_list
)

st.write("Selected Delivery Status:", selected_status)

# Warehouse Filter

warehouse_options = load_data(
    "SELECT warehouse_id FROM warehouse ORDER BY warehouse_id"
)

warehouse_list = ["All"]

warehouse_list.extend(
    [row["warehouse_id"] for row in warehouse_options]
)

selected_warehouse = st.sidebar.selectbox(
    "Select Warehouse",
    warehouse_list
)

st.write("Selected Warehouse:", selected_warehouse)

# Route Type Filter

route_options = load_data(
    "SELECT DISTINCT route_type FROM route ORDER BY route_type"
)

route_list = ["All"]

route_list.extend(
    [row["route_type"] for row in route_options
     if row["route_type"] is not None]
)

selected_route = st.sidebar.selectbox(
    "Select Route Type",
    route_list
)

st.write("Selected Route Type:", selected_route)