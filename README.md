# Yearly Agricultural Data Analytics and Business Intelligence System

## Company

Bindisa Agriculture Private Limited

## Project Overview

This project is a Streamlit-based agriculture analytics and business intelligence dashboard for yearly crop, cost, revenue, profit, weather, and yield analysis. It includes a 3D-style crop spotlight section, slicers, KPI cards, Plotly visuals, CSV data, SQL scripts, an Excel dashboard workbook, and machine learning scripts.

## Technology Stack

- Python
- Streamlit
- Plotly
- Pandas / NumPy
- Scikit-learn
- MySQL / Advanced SQL
- Advanced Excel
- Power BI

## Main Files

```text
Bindisa_Agriculture_BI_Project6-main/
├── app.py
├── requirements.txt
├── bindisa_agriculture_yearly_data.csv
├── assets/crops/
├── yearly_summary.csv
├── crop_summary.csv
├── region_summary.csv
├── cost_summary.csv
├── 01_create_database.sql
├── 02_advanced_analysis_queries.sql
├── 03_powerbi_views.sql
├── Bindisa_Agriculture_Advanced_Dashboard.xlsx
└── guide/report files
```

## How To Run The Streamlit Dashboard

1. Install Python 3.10 or newer.
2. Open a terminal inside this project folder.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Start the dashboard:

```bash
streamlit run app.py
```

5. Open the local URL shown in the terminal, usually:

```text
http://localhost:8501
```

The dashboard reads `bindisa_agriculture_yearly_data.csv` from the project root. If that CSV is missing, the app generates demo data automatically.

The dashboard also includes local 3840x2160 crop image assets in `assets/crops/`, so the crop cards, command view, and profile page do not depend on external image URLs.

## Streamlit Cloud Deployment

Use these settings:

- Main file path: `app.py`
- Python dependencies: `requirements.txt`
- Data file: keep `bindisa_agriculture_yearly_data.csv` in the same folder as `app.py`

## Optional Python Scripts

Run these from the project folder if needed:

```bash
python generate_data.py
python analytics.py
python yield_prediction.py
python create_excel_dashboard.py
```

## Optional SQL / Power BI Setup

Open MySQL Workbench and run:

```text
01_create_database.sql
02_advanced_analysis_queries.sql
03_powerbi_views.sql
```

Then edit the MySQL credentials in `load_data_to_mysql.py` and run:

```bash
python load_data_to_mysql.py
```

Power BI can connect to:

```text
Database: bindisa_agriculture_bi
```

## Dashboard KPIs

- Total Revenue
- Total Profit
- Total Cost
- Profit Margin %
- Total Production
- Average Yield
- Best Performing Crop
- Best Performing Region
- Cost Per Hectare
- Revenue Growth %
- Rainfall Impact on Yield
