# Workday ETL to Redshift Pipeline

"""
Overview:
This script extracts data from Workday (via REST API or exported reports), stages it in AWS S3,
and then loads it into an AWS Redshift data warehouse.
Includes error handling and is compatible for deployment as an AWS Lambda function.
"""

import boto3
import pandas as pd
import requests
import psycopg2
import io
import os
from datetime import datetime
import logging

# Set up logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Configuration (to be set via Lambda environment variables or hardcoded for testing)
WORKDAY_API_URL = os.environ.get("WORKDAY_API_URL", "https://your-workday-instance.com/api/reports")
WORKDAY_REPORT_NAME = os.environ.get("WORKDAY_REPORT_NAME", "YourWorkdayReport")
S3_BUCKET = os.environ.get("S3_BUCKET", "your-s3-bucket")
S3_KEY_PREFIX = os.environ.get("S3_KEY_PREFIX", "workday/staging/")
REDSHIFT_TABLE = os.environ.get("REDSHIFT_TABLE", "staging.workday_data")
AWS_REGION = os.environ.get("AWS_REGION", "us-east-1")
REDSHIFT_CREDENTIALS = {
    "host": os.environ.get("REDSHIFT_HOST", "your-redshift-cluster.amazonaws.com"),
    "port": int(os.environ.get("REDSHIFT_PORT", 5439)),
    "user": os.environ.get("REDSHIFT_USER", "your_user"),
    "password": os.environ.get("REDSHIFT_PASSWORD", "your_password"),
    "dbname": os.environ.get("REDSHIFT_DBNAME", "your_database")
}
IAM_ROLE = os.environ.get("IAM_ROLE", "your-redshift-iam-role")

# Extract from Workday
def extract_workday_data():
    try:
        response = requests.get(f"{WORKDAY_API_URL}/{WORKDAY_REPORT_NAME}?format=json")
        response.raise_for_status()
        data = response.json()
        df = pd.json_normalize(data['Report_Entry'])
        return df
    except Exception as e:
        logger.error(f"Failed to extract data from Workday: {e}")
        raise

# Stage to S3
def stage_to_s3(df: pd.DataFrame, filename: str):
    try:
        s3 = boto3.client('s3', region_name=AWS_REGION)
        buffer = io.StringIO()
        df.to_csv(buffer, index=False)
        buffer.seek(0)
        key = f"{S3_KEY_PREFIX}{filename}"
        s3.put_object(Bucket=S3_BUCKET, Key=key, Body=buffer.getvalue())
        return key
    except Exception as e:
        logger.error(f"Failed to stage data to S3: {e}")
        raise

# Load to Redshift using COPY
def load_to_redshift(s3_key: str):
    try:
        conn = psycopg2.connect(**REDSHIFT_CREDENTIALS)
        cur = conn.cursor()
        copy_query = f"""
        COPY {REDSHIFT_TABLE}
        FROM 's3://{S3_BUCKET}/{s3_key}'
        IAM_ROLE '{IAM_ROLE}'
        FORMAT AS CSV
        IGNOREHEADER 1
        REGION '{AWS_REGION}';
        """
        cur.execute(copy_query)
        conn.commit()
        cur.close()
        conn.close()
    except Exception as e:
        logger.error(f"Failed to load data into Redshift: {e}")
        raise

# Main ETL Flow
def run_etl():
    try:
        logger.info("Extracting Workday data...")
        df = extract_workday_data()
        logger.info("Staging to S3...")
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"workday_data_{timestamp}.csv"
        s3_key = stage_to_s3(df, filename)
        logger.info("Loading into Redshift...")
        load_to_redshift(s3_key)
        logger.info("ETL process completed successfully.")
    except Exception as e:
        logger.error("ETL process failed.", exc_info=True)
        raise

# AWS Lambda Handler
def lambda_handler(event, context):
    run_etl()
    return {"status": "success"}

if __name__ == "__main__":
    run_etl()
