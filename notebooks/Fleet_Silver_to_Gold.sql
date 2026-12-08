-- Databricks notebook source
--Downtime by Vehicle Type
CREATE OR REPLACE TABLE fleetanalytics_databricks.fleet_analytics.gold_vehicle_by_DI AS
SELECT v.vehicle_type,ROUND(SUM(i.downtime_hours)) AS total_downtime
FROM fleetanalytics_databricks.fleet_analytics.silver_incidents i
JOIN fleetanalytics_databricks.fleet_analytics.silver_vehicles v
ON i.vehicle_id = v.vehicle_id
GROUP BY v.vehicle_type
ORDER BY total_downtime DESC;

-- COMMAND ----------

--Ranking the vehicles  by maintenance cost
CREATE OR REPLACE TABLE fleetanalytics_databricks.fleet_analytics.gold_vehicle_by_cost AS   
SELECT v.vehicle_type, ROUND(SUM(i.maintenance_cost)) AS total_maintenance_cost
FROM fleetanalytics_databricks.fleet_analytics.silver_incidents i
JOIN fleetanalytics_databricks.fleet_analytics.silver_vehicles v
ON i.vehicle_id = v.vehicle_id
GROUP BY v.vehicle_type
ORDER BY total_maintenance_cost DESC;

-- COMMAND ----------

--Cost by Incident Type
CREATE OR REPLACE TABLE fleetanalytics_databricks.fleet_analytics.gold_incident_cost AS   
SELECT incident_type,ROUND(SUM(maintenance_cost)) AS total_maintenance_cost
FROM fleetanalytics_databricks.fleet_analytics.silver_incidents
GROUP BY incident_type;

-- COMMAND ----------

--Cost by Depot
CREATE OR REPLACE TABLE fleetanalytics_databricks.fleet_analytics.gold_depot_cost AS
SELECT depot,ROUND(SUM(maintenance_cost)) AS total_maintenance_cost
FROM fleetanalytics_databricks.fleet_analytics.silver_incidents
JOIN fleetanalytics_databricks.fleet_analytics.silver_vehicles
ON silver_incidents.vehicle_id = silver_vehicles.vehicle_id
GROUP BY depot
ORDER BY total_maintenance_cost DESC;


-- COMMAND ----------

--Downtime by Vehicle Age
CREATE OR REPLACE TABLE fleetanalytics_databricks.fleet_analytics.gold_downtime_by_age AS
SELECT vehicle_age_years,ROUND(SUM(downtime_hours)) AS total_downtime
FROM fleetanalytics_databricks.fleet_analytics.silver_incidents
JOIN fleetanalytics_databricks.fleet_analytics.silver_vehicles
ON silver_incidents.vehicle_id = silver_vehicles.vehicle_id
GROUP BY vehicle_age_years
ORDER BY total_downtime DESC;