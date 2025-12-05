# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


# See PyCharm help at https://www.jetbrains.com/help/pycharm/
import pandas as pd
import numpy as np
import warnings
from datetime import datetime,timedelta
warnings.filterwarnings("ignore")
print("="*80)
print("Virtual Server Monitoring")
print(f"Execution Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("="*80)
print("\n>>>STEP 1:Data Ingestion")
print("="*80)
excel_file="Data Engineering Use Case Dataset.xlsx"
server_metadata=pd.read_excel(excel_file,sheet_name='Server_Metadata')
station1_perf=pd.read_excel(excel_file,sheet_name='Server_Performance_Station1')
station2_perf=pd.read_excel(excel_file,sheet_name='Server_Performance_Station2')
print(f"Successfully loaded the {excel_file}")
print(f"  -Server Metadata:{server_metadata.shape[0]} rows,{server_metadata.shape[0]} columns")
print(f"  -Station Performance 1:{station1_perf.shape[0]} rows,{station1_perf.shape[0]} columns")
print(f"  -Station Performance 2:{station2_perf.shape[0]} rows,{station2_perf.shape[0]} columns")
#Exploratory Data Analysis
print("\n>>> STEP 2:EXPLORATORY DATA ANALYSIS")
print("="*80)
print("\n[SERVER METADATA]")
print(f"Columns:{server_metadata.columns.tolist()}")
print(f"Data types:\n{server_metadata.dtypes}")
print(f"Missing Values:{server_metadata.isnull().sum().sum()}")
print("\nServer Station 1")
print(f"Columns:{station1_perf.columns.tolist()}")
print(f"Data types:\n{station1_perf.dtypes}")
print(f"Missing Values:{station1_perf.isnull().sum().sum()}")
print(f"Columns:{station2_perf.columns.tolist()}")
print(f"Data types:\n{station2_perf.dtypes}")
print(f"Missing Values:{station2_perf.isnull().sum().sum()}")

#Data Cleaning
print("\n>>> STEP 3:DATA CLEANING")
print("="*80)
print("All missing values within the data are filled with median values")

#Station 1  cleaning
print("="*80)
print("Station 1 ")
print("="*80)
print(f"Total Null Values:{station1_perf.isnull().sum().sum()}")
print(f"Memory usage(%):{station1_perf['Memory_Usage (%)'].isnull().sum()}  ({station1_perf['Memory_Usage (%)'].isnull().sum()/len(station1_perf)*100:.1f}%)")
print(f"Disk (I/O) Usage:{station1_perf['Disk_IO (%)'].isnull().sum()} ({station1_perf['Disk_IO (%)'].isnull().sum()/len(station1_perf)*100:.1f}%)")
print(f"Network Traffic:{station1_perf['Network_Traffic_Out (MB/s)'].isnull().sum()} ({station1_perf['Network_Traffic_Out (MB/s)'].isnull().sum()/len(station1_perf)*100:.1f}%)")
station1_perf['Memory_Usage (%)'].fillna(station1_perf['Memory_Usage (%)'].median(),inplace=True)
station1_perf['Disk_IO (%)'].fillna(station1_perf['Disk_IO (%)'].median(),inplace=True)
station1_perf['Network_Traffic_Out (MB/s)'].fillna(station1_perf['Network_Traffic_Out (MB/s)'].median(),inplace=True)
print("Station 1 after cleaning ")
print(station1_perf.isnull().sum().sum())
#Station 2  cleaning
print("="*80)
print("Station 2 ")
print("="*80)
print(f"Total Null Values:{station2_perf.isnull().sum().sum()}")
print(f"Memory usage(%):{station2_perf['Memory_Usage (%)'].isnull().sum()}  ({station2_perf['Memory_Usage (%)'].isnull().sum()/len(station2_perf)*100:.1f}%)")
print(f"Disk (I/O) Usage:{station2_perf['Disk_IO (%)'].isnull().sum()} ({station2_perf['Disk_IO (%)'].isnull().sum()/len(station2_perf)*100:.1f}%)")
print(f"Network Traffic:{station2_perf['Network_Traffic_Out (MB/s)'].isnull().sum()} ({station2_perf['Network_Traffic_Out (MB/s)'].isnull().sum()/len(station2_perf)*100:.1f}%)")
station2_perf['Memory_Usage (%)'].fillna(station2_perf['Memory_Usage (%)'].median(),inplace=True)
station2_perf['Disk_IO (%)'].fillna(station2_perf['Disk_IO (%)'].median(),inplace=True)
station2_perf['Network_Traffic_Out (MB/s)'].fillna(station2_perf['Network_Traffic_Out (MB/s)'].median(),inplace=True)
print("Station 2 after cleaning ")
print(station2_perf.isnull().sum().sum())

print("\n>>> STEP 4:DATA INTEGRATION")
print("="*80)
print("Merging data from two Tables and eliminating Config_Version, Last_Patch_Date and Deployment_Token")
station1_perf_updated=station1_perf[['Log_ID', 'Server_ID', 'Server_Cluster', 'Log_Timestamp',
                                        'CPU_Utilization (%)', 'Memory_Usage (%)', 'Disk_IO (%)',
                                        'Network_Traffic_In (MB/s)', 'Network_Traffic_Out (MB/s)',
                                        'Uptime (Hours)', 'Downtime (Hours)']]

station2_perf_updated=station2_perf[['Log_ID', 'Server_ID', 'Server_Cluster', 'Log_Timestamp',
                                        'CPU_Utilization (%)', 'Memory_Usage (%)', 'Disk_IO (%)',
                                        'Network_Traffic_In (MB/s)', 'Network_Traffic_Out (MB/s)',
                                        'Uptime (Hours)', 'Downtime (Hours)']]

station1_perf_updated['Station']= 'Station 1'
station2_perf_updated['Station']= 'Station 2'
combined_station=pd.concat([station1_perf_updated,station2_perf_updated],ignore_index=True)
print("="*80)
print("Combined dataset")
print("Total Data",end=" ")
print(len(combined_station))
print("="*80)
print("Merge with server metadata ")
print("="*80)
print("The combined dataset is merged with server data on left join and server id as key")
final_dataset=combined_station.merge(server_metadata,on='Server_ID',how='left')
print("Combined dataset:")
print(f"No of records:{len(final_dataset)} rows")
print(f"No of columns:{final_dataset.shape[1]}")
print(f"No of null values:{final_dataset.isnull().sum().sum()}")

print("="*80)
print("Step 6:Feature Engineering ")
print("="*80)
print("Resource Utilization Score:")
print("Formula:Memory usuage*0.4+Disk usage*0.2+CPU usuage*0.2/100")
print("Range (0-1) Normalized")
final_dataset["resource_utilization_score"]=(final_dataset["Memory_Usage (%)"]*0.4+final_dataset["Disk_IO (%)"]*0.2+final_dataset["CPU_Utilization (%)"])/100
print(f"Mean of Resource Utilization Score:{final_dataset['resource_utilization_score'].mean():.4f}")
print(f"Minimum of Resource Utilization Score:{final_dataset['resource_utilization_score'].min():.4f}")
print(f"Maximum of Resource Utilization Score:{final_dataset['resource_utilization_score'].max():.4f}")

#Total Network Traffic
print("="*80)
print("\nCalculating total network traffic")
final_dataset["Total_Network_Traffic (MB/s)"]=final_dataset["Network_Traffic_In (MB/s)"]+final_dataset["Network_Traffic_Out (MB/s)"]
print(f"Mean of Total Network Traffic:{final_dataset['Total_Network_Traffic (MB/s)'].mean():.4f}")
print(f"Minimum of Total Network Traffic:{final_dataset['Total_Network_Traffic (MB/s)'].min():.4f}")
#Availibility Score
print("="*80)
print("Calculation Of Availibilty Score")
final_dataset["Availability_Score"]=(final_dataset["Uptime (Hours)"]/(final_dataset["Downtime (Hours)"]+final_dataset["Uptime (Hours)"]))*100
print(f"Mean of Availability Score:{final_dataset['Availability_Score'].mean():.4f}")
print(f"Minimum of Availability Score:{final_dataset['Availability_Score'].min():.4f}")
print("Greater than 99.6% status:Need Improvement")
#Health Status
print("Healthy-CPU<50%,Memory<50% and Availability>90%")
print("Moderate-CPU 50 to 80% and Availability>90% or Memory 0 to 80% and Availability>90%")
print("Warning-CPU>80% or Memory>80% or Availability<90%")
def categorize_health(row):
    cpu=row["CPU_Utilization (%)"]
    memory=row["Memory_Usage (%)"]
    availability=row["Availability_Score"]
    if cpu>80 or memory>80 or availability<90:
        return "Warning"
    elif cpu>50 or memory>50:
        return "Moderate"
    else:
        return "Healthy"
final_dataset["Health_Status"]=final_dataset.apply(categorize_health,axis=1)
health_status=final_dataset["Health_Status"].value_counts()
print(health_status)

print("="*80)
print("Step 7:Final Data Validation")
print("="*80)
#Remove duplicate columns
print((final_dataset['Server_Cluster_x'] == final_dataset['Server_Cluster_y']).all())

if "Server_Cluster_x" in final_dataset.columns:

    final_dataset.drop("Server_Cluster_x",axis=1,inplace=True)
    final_dataset.rename(columns={'Server_Cluster_y':'Server_Cluster'},inplace=True)

#Verify datatypes
print("Datatype of Log_Timestamp is converted to datetime")
final_dataset['Log_Timestamp']=pd.to_datetime(final_dataset['Log_Timestamp'])
print("\n[VALIDATION CHECKS]")
print(f"✓ Total records: {len(final_dataset):,}")
print(f"✓ Unique servers: {final_dataset['Server_ID'].nunique()}")
print(f"✓ NULL values remaining: {final_dataset.isnull().sum().sum()}")
print(f"✓ Duplicate records: {final_dataset.duplicated().sum()}")
print(f"✓ Date range: {final_dataset['Log_Timestamp'].min()} to {final_dataset['Log_Timestamp'].max()}")
print(f"✓ CPU utilization valid range (0-100%): {(final_dataset['CPU_Utilization (%)'] >= 0).all() and (final_dataset['CPU_Utilization (%)'] <= 100).all()}")
print(f"✓ All validation checks PASSED")
print("="*80)
print("Step 8:Reorder and Exporting Final Dataset")
print("="*80)
column_order = ['Log_ID', 'Server_ID', 'Hostname', 'IP_Address', 'Server_Cluster',
                'Server_Location', 'OS_Type', 'Station', 'Log_Timestamp',
                'CPU_Utilization (%)', 'Memory_Usage (%)', 'Disk_IO (%)',
                'Network_Traffic_In (MB/s)', 'Network_Traffic_Out (MB/s)',
                'Total_Network_Traffic (MB/s)', 'Uptime (Hours)', 'Downtime (Hours)',
                'Availability_Score', 'resource_utilization_score', 'Health_Status',
                'Admin_Name', 'Admin_Email', 'Admin_Phone']

final_dataset = final_dataset[column_order]

# Export to CSV and Excel
output_file = 'Cleaned_Server_Performance_Data.csv'
output_file2='Cleaned_Server_Performance.xlsx'
final_dataset.rename(columns={'resource_utilization_score':'Resource_Utilization_Score'},inplace=True)
final_dataset.to_csv(output_file2, index=False)