# Event-Driven ETL Pipeline using AWS

## Overview
This project demonstrates an end-to-end serverless ETL pipeline using AWS services. It simulates near real-time data ingestion, transformation, and querying.

## Architecture
Python Script → S3 (raw) → Lambda → Glue → S3 (processed) → Athena

## Tools Used
- Python (boto3)
- AWS S3 (Data Lake)
- AWS Lambda (Event Trigger)
- AWS Glue (ETL - PySpark)
- Amazon Athena (Query Engine)

## Workflow
1. Python script uploads CSV files into S3 (raw layer)
2. S3 event triggers Lambda automatically
3. Lambda invokes Glue job
4. Glue transforms CSV into Parquet format
5. Data is stored in S3 processed layer partitioned by year
6. Athena queries processed data using SQL

## Features
- Event-driven architecture
- Serverless pipeline
- Partitioned Parquet storage
- Automated ETL workflow

## Sample Queries (Athena)

### Top winning teams
```sql
SELECT winner, COUNT(*) AS wins
FROM ipl_clean
GROUP BY winner
ORDER BY wins DESC;