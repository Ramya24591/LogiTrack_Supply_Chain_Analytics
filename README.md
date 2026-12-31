# LogiTrack: Supply Chain & Logistics Performance Analytics

## Project Overview

LogiTrack is a data analytics project designed to evaluate supply chain
and logistics performance. It analyses shipment, delivery, warehouse,
driver, vehicle, route and customer-feedback data to identify
operational patterns and support data-driven decisions.

The project combines Python-based data analysis, MySQL queries and an
interactive Streamlit dashboard.

## Objectives

-   Analyse delivery performance and identify delay patterns.
-   Evaluate driver performance and workload.
-   Examine vehicle utilisation and route performance.
-   Understand customer ratings across delivery statuses.
-   Present key performance indicators (KPIs) and business insights in
    an interactive dashboard.

## Datasets

The project uses seven related datasets:

  Dataset       Purpose
  ------------- -------------------------------------------------
  `warehouse`   Warehouse information
  `driver`      Driver details and experience
  `vehicle`     Vehicle type, capacity, fuel type and status
  `route`       Route type and distance
  `shipping`    Shipment details, dates, weight and related IDs
  `delivery`    Actual delivery date, status and delay hours
  `feedback`    Customer ratings linked to deliveries

The datasets are connected using their corresponding IDs, such as
`shipment_id`, `warehouse_id`, `driver_id`, `vehicle_id`, `route_id` and
`delivery_id`.

## Tools and Technologies

-   **Python** -- data processing and analysis
-   **Pandas and NumPy** -- data cleaning, transformation and analysis
-   **Matplotlib and Seaborn** -- exploratory data visualisation
-   **Plotly** -- interactive visualisations
-   **MySQL** -- relational data storage and SQL analysis
-   **Streamlit** -- interactive dashboard
-   **VS Code and Jupyter Notebook** -- development environment
-   **Git and GitHub** -- version control

## Project Workflow

1.  Understand the business problem.
2.  Collect and understand the datasets.
3.  Create a data dictionary.
4.  Clean and preprocess the data.
5.  Store structured data in MySQL.
6.  Perform SQL-based business analysis.
7.  Engineer useful features.
8.  Conduct exploratory data analysis (EDA).
9.  Create interactive visualisations.
10. Develop the Streamlit dashboard.
11. Summarise findings and provide business recommendations.

## Exploratory Data Analysis

EDA was used to understand the data and identify patterns before
building the dashboard. The analysis included:

-   Shipment priority distribution.
-   Delivery status distribution.
-   Delivery activity by day of the week.
-   Delay severity distribution.
-   Monthly delivery-status trends.
-   Correlation analysis among operational variables.
-   Distance-category analysis.
-   Driver experience-level analysis.

The visualisations help identify delivery patterns, workload differences
and possible relationships between operational factors.

## SQL Business Analysis

SQL analysis was performed using the `logitrack` database. The analysis
covers the following 13 business questions:

1.  Overall Delivery Performance
2.  Average Delay by Route Type
3.  Top Performing Drivers
4.  Delivery Performance by Warehouse
5.  Monthly Delivery Trends
6.  Vehicle Utilisation
7.  Rating by Delivery Status
8.  Delay Analysis by Distance Category
9.  Driver Performance by Experience Level
10. Day of Week Analysis
11. Shipment Priority Analysis
12. Vehicle Type Analysis
13. Customer Feedback and Delivery Status

The queries use SQL concepts such as filtering, grouping, aggregation,
conditional expressions, joins and sorting.

## Interactive Plotly Visualisations

The interactive visualisation work includes:

-   Delivery status distribution.
-   Average delay by route type.
-   Monthly delivery trends.
-   Average delay by warehouse.
-   Top 10 drivers by average rating.
-   Driver experience versus performance.
-   Driver workload distribution.
-   Vehicle utilisation by vehicle type.
-   Route performance comparison.
-   Distance versus delivery delay.
-   Customer rating distribution.
-   Customer rating by delivery status.
-   Monthly customer rating trend.

Plotly interactions support hovering, zooming and examining chart
details. The monthly customer rating trend uses shipment month because
the joined analysis dataset groups ratings by the available shipment
date.

## Streamlit Dashboard

The Streamlit dashboard organises the analysis into six sections:

1.  **Business Overview** -- key delivery and shipment KPIs.
2.  **Delivery Analysis** -- delivery status, route delays, monthly
    trends and warehouse delays.
3.  **Driver Performance** -- driver ratings, experience and workload.
4.  **Vehicle & Route Analysis** -- vehicle utilisation and route
    performance.
5.  **Customer Feedback** -- rating distribution and rating comparisons.
6.  **SQL Queries** -- selectable business questions with their result
    tables.

### Dashboard Filters

The dashboard includes filters for:

-   Date / Month
-   Delivery Status
-   Warehouse
-   Route Type
-   Driver
-   Vehicle Type

The selected filters are intended to update the dashboard analysis
dynamically.

## Repository Structure

A typical project structure is shown below. File names may differ
slightly depending on the final project version.

``` text
LogiTrack_Supply_Chain_Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_Data_Collection_and_Understanding.ipynb
│   ├── 02_Data_Cleaning_and_Preprocessing.ipynb
│   ├── 03_SQL_Data_Storage.ipynb
│   ├── 04_SQL_Analysis.ipynb
│   ├── 05_Feature_Engineering.ipynb
│   ├── 06_Exploratory_Data_Analysis.ipynb
│   └── 07_Interactive_Visualizations_Plotly.ipynb
│
├── sql/
│   ├── 01_Create_LogiTrack_Database.sql
│   ├── 02_Create_Tables.sql
│   └── 03_SQL_Analysis.sql
│
├── dashboard/
│   └── app.py
│
├── reports/
│   └── eda_graphs/
│
├── docs/
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

``` bash
git clone https://github.com/Ramya24591/LogiTrack_Supply_Chain_Analytics.git
cd LogiTrack_Supply_Chain_Analytics
```

### 2. Create and activate a virtual environment

``` bash
python -m venv .venv
```

Windows PowerShell:

``` powershell
.venv\Scripts\Activate.ps1
```

### 3. Install required packages

If a `requirements.txt` file is available:

``` bash
pip install -r requirements.txt
```

Otherwise, install the main packages:

``` bash
pip install pandas numpy matplotlib seaborn plotly streamlit mysql-connector-python python-dotenv statsmodels
```

### 4. Configure MySQL connection

Create a `.env` file in the project root. Add your own MySQL connection
details:

``` env
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=logitrack
```

Do not upload `.env` to GitHub. Keep it excluded in `.gitignore`.

### 5. Create and populate the database

Open MySQL and execute the SQL scripts in the `sql/` folder in the
appropriate order:

1.  `01_Create_LogiTrack_Database.sql`
2.  `02_Create_Tables.sql`
3.  Load the required dataset records into the tables.
4.  `03_SQL_Analysis.sql`

### 6. Run the Streamlit dashboard

From the project root, run:

``` bash
streamlit run dashboard/app.py
```

Streamlit will provide a local URL in the terminal. Open that URL in
your browser.

## Key Business Insights

The SQL analysis identified several points for operational review:

-   Medium-priority shipments recorded a 75.23% delivery success rate,
    compared with 74.88% for High and 71.23% for Low priority shipments.
-   Low-priority shipments had the highest average delay among the
    priority categories at 7.02 hours.
-   Average customer ratings differed by delivery status, with Delivered
    records receiving the highest average rating.
-   Delivery performance varied across warehouses and route categories.
-   Vehicle utilisation differed by vehicle type.

These findings describe patterns in the analysed dataset. They do not,
by themselves, establish the causes of delays or differences in
performance.

## Future Enhancements

-   Add more detailed root-cause analysis for delayed deliveries.
-   Improve monitoring of vehicle capacity and utilisation.
-   Add predictive models for delivery delays.
-   Develop driver and warehouse performance alerts.
-   Add automated data refresh and dashboard deployment.
-   Extend the dashboard with additional operational KPIs.

## Author

**LogiTrack Supply Chain Analytics Project**

GitHub Repository:\
https://github.com/Ramya24591/LogiTrack_Supply_Chain_Analytics
