#  Farm ETL Pipeline

A professional Data Engineering project that automates the processing of agricultural data to calculate crop profitability.

##  Overview
This pipeline extracts raw data from a SQLite database, transforms it using **Python** and **Pandas** to calculate key business metrics, and loads the final analytics into a dedicated reporting table.

###  Calculated KPIs
- **Total Revenue**: Calculated from harvest quantities and unit prices.
- **Total Cost**: Aggregated from various farm operations (plowing, sowing, etc.).
- **Net Profit**: Revenue minus total costs.
- **Profit Margin (%)**: Efficiency ratio for each crop type.

##  Tech Stack
- **Language:** Python 3.x
- **Data Manipulation:** Pandas
- **Database:** SQLite
- **Visualization:** Matplotlib

##  Project Structure
- `etl_pipeline.py`: The main Python script containing the ETL logic.
- `database_schema.sql`: SQL script to initialize tables and sample data.
- `farm_database.db`: The SQLite database file.
- `profit_chart.png`: Automatically generated KPI visualization.

##  Results
The pipeline generates a visual report (`profit_chart.png`) and a database table `PROFIT_ANALYSIS_REPORT` for further business analysis.
