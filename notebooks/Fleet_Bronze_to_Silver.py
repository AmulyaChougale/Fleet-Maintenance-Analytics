# Databricks notebook source
# MAGIC %md
# MAGIC #### Read data from the fleet_analytics schema and display the number of rows and cols

# COMMAND ----------

import pandas as pd

catalog = "fleetanalytics_databricks"
schema = "fleet_analytics"

vehicles_df = spark.sql(
    f"SELECT * FROM {catalog}.{schema}.bronze_vehicles"
).toPandas()

incidents_df = spark.sql(
    f"SELECT * FROM {catalog}.{schema}.bronze_incidents_raw"
).toPandas()

quality_df = spark.sql(
    f"SELECT * FROM {catalog}.{schema}.bronze_data_quality_log"
).toPandas()

print("Vehicles:", vehicles_df.shape)
print("Incidents:", incidents_df.shape)
print("Quality log:", quality_df.shape)

# COMMAND ----------

# MAGIC %md
# MAGIC #### Data validation:Information,null values,duplicate records,unique values

# COMMAND ----------

print("Column information:")
print(incidents_df.info())

print("\nMissing values:")
print(incidents_df.isnull().sum())

print("\nExact duplicate rows:")
print(incidents_df.duplicated().sum())

print("\nUnique incident IDs:")
print(incidents_df["incident_id"].nunique())

# COMMAND ----------

# MAGIC %md
# MAGIC #### Display the vehicles that have recorded more than 1(Duplicate records)

# COMMAND ----------

duplicate_groups = (
    incidents_df.groupby(
        ["vehicle_id", "incident_date", "incident_type"]
    )
    .size()
    .reset_index(name="record_count")
)

duplicate_groups = duplicate_groups[
    duplicate_groups["record_count"] > 1
]

print(duplicate_groups)

# COMMAND ----------

# MAGIC %md
# MAGIC #### Display the records details that have occurred twice 

# COMMAND ----------

duplicate_records = incidents_df[
    incidents_df.duplicated(
        subset=["vehicle_id", "incident_date", "incident_type"],
        keep=False
    )
].copy()

duplicate_records = duplicate_records.sort_values(
    by=["vehicle_id", "incident_date", "incident_type"]
)

display(duplicate_records)

# COMMAND ----------

# MAGIC %md
# MAGIC ####  Incident records with the lower downtime 

# COMMAND ----------

duplicate_records = duplicate_records.sort_values(
    by=["vehicle_id", "incident_date", "incident_type", "downtime_hours"]
)

eliminated_duplicates = duplicate_records.drop_duplicates(
    subset=["vehicle_id", "incident_date", "incident_type"],
    keep="first"
).copy()

eliminated_duplicates["reason"] = "Potential double-logged incident - lower downtime"

display(eliminated_duplicates)  

# COMMAND ----------

# MAGIC %md
# MAGIC #### Preparation of silver incident table

# COMMAND ----------

silver_incidents = incidents_df.drop(
    index=eliminated_duplicates.index
).copy()

print("Original incident count:", len(incidents_df))
print("Eliminated records:", len(eliminated_duplicates))
print("Cleaned incident count:", len(silver_incidents))

# COMMAND ----------

remaining_duplicates = silver_incidents.duplicated(
    subset=["vehicle_id", "incident_date", "incident_type"]
).sum()

print("Remaining potential double-logs:", remaining_duplicates)

# COMMAND ----------

invalid_vehicle_records = silver_incidents[
    ~silver_incidents["vehicle_id"].isin(vehicles_df["vehicle_id"])
].copy()

print("Invalid vehicle records:", len(invalid_vehicle_records))

# COMMAND ----------

invalid_numeric_records = silver_incidents[
    (silver_incidents["downtime_hours"] < 0) |
    (silver_incidents["maintenance_cost"] < 0)
].copy()

print("Records with negative values:", len(invalid_numeric_records))

# COMMAND ----------

silver_incidents["incident_date"] = pd.to_datetime(
    silver_incidents["incident_date"],
    errors="coerce"
)

silver_incidents["downtime_hours"] = pd.to_numeric(
    silver_incidents["downtime_hours"],
    errors="coerce"
)

silver_incidents["maintenance_cost"] = pd.to_numeric(
    silver_incidents["maintenance_cost"],
    errors="coerce"
)

print(silver_incidents.dtypes)

# COMMAND ----------

print("Final Silver row count:", len(silver_incidents))
print("Missing values:")
print(silver_incidents.isnull().sum())

print("Unique incident IDs:", silver_incidents["incident_id"].nunique())
print("Exact duplicate rows:", silver_incidents.duplicated().sum())

# COMMAND ----------

spark_df = spark.createDataFrame(eliminated_duplicates)

spark_df.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable("fleetanalytics_databricks.fleet_analytics.silver_eliminated_incidents")


# COMMAND ----------

spark_df = spark.createDataFrame(vehicles_df)

spark_df.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable("fleetanalytics_databricks.fleet_analytics.silver_vehicles")

# COMMAND ----------

spark_df = spark.createDataFrame(silver_incidents)

spark_df.write.mode("overwrite").option("overwriteSchema", "true") .saveAsTable("fleetanalytics_databricks.fleet_analytics.silver_incidents")

# COMMAND ----------

# MAGIC %md
# MAGIC