import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

def run_etl():
    conn = sqlite3.connect('farm_database.db')
    cursor = conn.cursor()

    try:
        with open('database_scheme.sql', 'r') as f:
            conn.executescript(f.read())
        print("Database schema initialized and data inserted.")
    except FileNotFoundError:
        print("Error: 'database_schema.sql' not found. Please check the filename.")
        return

    harvest_df = pd.read_sql_query("SELECT Crop_ID, (Quantity_KG * Unit_Price) as Revenue FROM HARVESTS", conn)
    costs_df = pd.read_sql_query("SELECT Crop_ID, SUM(Cost) as Total_Cost FROM OPERATIONS GROUP BY Crop_ID", conn)
    names_df = pd.read_sql_query("Select Crop_ID, Crop_Name FROM CROPS", conn)

    analytics_df = pd.merge(names_df, harvest_df, on='Crop_ID')
    analytics_df = pd.merge(analytics_df, costs_df, on='Crop_ID')

    analytics_df['Net_Profit'] = analytics_df['Revenue'] - analytics_df['Total_Cost']
    analytics_df['Profit_Margin_%'] = ((analytics_df['Net_Profit'] / analytics_df['Revenue']) * 100).round(2)

    print("Data transformation complete (KPIs calculated).")

    analytics_df.to_sql('PROFIT_ANALYSIS_REPORT', conn, if_exists='replace', index=False)

    plt.figure(figsize=(10,6))
    plt.bar(analytics_df['Crop_Name'], analytics_df['Net_Profit'], color='skyblue')
    plt.xlabel('Crop Type')
    plt.ylabel('Net Profit')
    plt.title('Net Profit per Crop Type')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.savefig('profit_chart.png')
    plt.show()

    print("KPI Chart saves as 'profit_chart.png'")
    print("\n--- FINAL ETL REPORT: CROP PROFITABILITY ---")
    print(analytics_df.round(2))

    conn.close()
    print("\n'PROFIT_ANALYSIS_REPORT' table is ready in the database.")


if __name__ == "__main__":
    run_etl()