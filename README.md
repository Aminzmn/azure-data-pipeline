# Cloud Data Pipeline for E-Commerce Analytics

This project simulates a serverless ETL (Extract, Transform, Load) data pipeline that would be deployed on a cloud platform like **Azure**. The Python script contains the core logic for processing raw e-commerce sales data into a clean, structured format ready for analysis.

## Pipeline Architecture (Conceptual)

This project is designed to run within a cloud architecture, following these steps:

1.  **Extract**: Raw data (e.g., JSON files) lands in a cloud storage service like **Azure Blob Storage**.
2.  **Transform**: An **Azure Function**, triggered by the new data, runs the Python script to clean, validate, and enrich the data.
    - It handles missing values.
    - It standardizes data (e.g., converting text to uppercase).
    - It calculates new fields (e.g., `total_sale`).
3.  **Load**: The clean, transformed data is loaded into a structured data warehouse like an **Azure SQL Database** for reporting and analytics in tools like Power BI.

## Technologies Used

- **Python 3**: For the core ETL logic.
- **Azure (Conceptual)**:
    - **Azure Functions**: For serverless compute.
    - **Azure Blob Storage**: For raw data ingestion.
    - **Azure SQL Database**: For the structured data destination.
    - **Azure Data Factory**: For orchestrating and scheduling the pipeline.

## How to Run the Simulation

1. Clone this repository.
2. Navigate to the project directory.
3. Run the Python script to see a simulation of the ETL process in your terminal:
   ```bash
   python pipeline_logic.py