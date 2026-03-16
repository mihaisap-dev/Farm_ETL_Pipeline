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

    harvest_df = pd.read_sql_query("SELECT Crop_ID, Quantity_KG, Unit_Price FROM HARVESTS", conn)
    costs_df = pd.read_sql_query("SELECT Crop_ID, Cost FROM OPERATIONS", conn)
    names_df = pd.read_sql_query("Select Crop_ID, Crop_Name FROM CROPS", conn)

    #Data Validation
    initial_harvest_count=len(harvest_df)
    harvest_df=harvest_df[(harvest_df['Quantity_KG']>0) & (harvest_df['Unit_Price']>0)]

    initial_costs_count=len(costs_df)
    costs_df=costs_df[costs_df['Cost']>=0].copy()

    if len(harvest_df)<initial_harvest_count:
        print(f"Warning: Dropped {initial_harvest_count-len(harvest_df)} invalid harvest records.")

    if len(costs_df)<initial_costs_count:
        print(f"Warning: Dropped {initial_costs_count-len(costs_df)} invalid costs records.")

    harvest_df['Revenue']=harvest_df['Quantity_KG']*harvest_df['Unit_Price']
    costs_df=costs_df.groupby('Crop_ID')['Cost'].sum().reset_index()
    costs_df.columns=['Crop_ID','Total_Cost']

    analytics_df = pd.merge(names_df, harvest_df[['Crop_ID', 'Revenue']], on='Crop_ID')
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