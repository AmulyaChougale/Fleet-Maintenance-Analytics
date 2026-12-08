#  Fleet Maintenance Analytics

An end-to-end data engineering and analytics project built using Databricks to analyze vehicle maintenance incidents, downtime, maintenance costs, and depot performance. 
The project implements a Bronze–Silver–Gold ETL workflow and an interactive dashboard to support data-driven fleet maintenance decisions.

## Purpose
The Fleet Analytics project provides insights into vehicle maintenance performance, enabling organizations to:
- Identify vehicle types with higher downtime
- Analyze maintenance costs across vehicle types and depots
- Understand incident frequency and distribution
- Evaluate downtime based on vehicle age
- Support better fleet maintenance plannin


##  Tech Stack
- Databricks 
- Python
- SQL 
- Databricks Jobs 


##  Data Source
Three source tables containing fleet and maintenance information:
- Vehicles – Vehicle details and depot information
- Incidents – Maintenance incident records, downtime and maintenance costs
- Data Quality Log – Data quality information


##  Features

###  Business Problem
Fleet operators need to understand the factors contributing to vehicle downtime and maintenance expenses.
Without consolidated analytics, identifying high-cost vehicle types, frequent incidents and depot-level maintenance patterns becomes difficult.


###  Goal
- Monitor vehicle downtime and maintenance costs
- Identify frequently occurring incident types
- Compare maintenance performance across depots
- Analyze downtime across vehicle age groups
- Support data-driven fleet maintenance decisions

### ETL Workflow 

- Bronze Layer: Stored the uploaded raw source tables.
- Silver Layer: Used Python and Pandas for data profiling, duplicate identification, cleaning and validation. Potential double-logged incidents were handled by retaining the record with higher downtime.
- Gold Layer: Used SQL aggregations to create five analytical tables.
- Automation: Configured a Databricks Job to execute the Silver Python notebook followed by the Gold SQL notebook.

### Dashboard Overview
- Downtime by Vehicle Type – Compares total downtime across vehicles.
- Maintenance Cost by Vehicle Type – Compares maintenance expenses across vehicle categories.
- Cost by Incident Type – Highlights maintenance expenses for different incident types.
- Incident Distribution by Type –  Displays incident frequency.
- Downtime by Vehicle Age Group – Analyzes downtime across vehicle age.
- Maintenance Cost by Depot – Compares maintenance costs across depots.


## Insights
- Identified vehicle types contributing to higher downtime and maintenance expenditure, helping prioritize maintenance efforts.
- Highlighted frequent and high-cost incident categories to identify areas requiring greater maintenance attention.
- Revealed depot-wise maintenance cost variations, enabling comparison of maintenance spending across locations.
- Analyzed downtime across vehicle age groups to understand the relationship between vehicle age and maintenance requirements.
- Consolidated fleet maintenance data into an interactive dashboard, enabling quicker performance analysis and more informed operational planning.

##  Dashboard Preview
![Fleet_Analytics Dashboard](dashboard/Fleet%20Analytics_snapshot.jpg)

