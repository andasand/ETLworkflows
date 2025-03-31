import cx_Oracle
import boto3
import csv
import os
from datetime import datetime
import psycopg2

# Oracle connection
oracle_dsn = cx_Oracle.makedsn("oracle_host", 1521, service_name="ORCL")
oracle_conn = cx_Oracle.connect(user="your_user", password="your_pass", dsn=oracle_dsn)
oracle_cursor = oracle_conn.cursor()

# S3 & Redshift config
s3_bucket = "your-s3-bucket"
s3_key = f"peoplesoft/employee_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
local_csv = "/tmp/employee_data.csv"
redshift_table = "employee"
aws_region = "us-east-1"

# Query Oracle
oracle_cursor.execute("SELECT EMPLOYEE_ID, FIRST_NAME, LAST_NAME, JOB_TITLE, DEPARTMENT, HIRE_DATE, STATUS FROM PS_EMPLOYEE")

# Write to CSV
with open(local_csv, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([i[0] for i in oracle_cursor.description])  # headers
    writer.writerows(oracle_cursor)

# Upload to S3
s3 = boto3.client("s3")
s3.upload_file(local_csv, s3_bucket, s3_key)

# Redshift COPY
redshift_conn = psycopg2.connect(
    dbname="your_db",
    host="your-redshift-endpoint",
    port="5439",
    user="your_user",
    password="your_password"
)
redshift_cursor = redshift_conn.cursor()

copy_sql = f"""
COPY {redshift_table}
FROM 's3://{s3_bucket}/{s3_key}'
IAM_ROLE 'arn:aws:iam::your-account-id:role/your-redshift-role'
CSV
IGNOREHEADER 1
REGION '{aws_region}';
"""

redshift_cursor.execute(copy_sql)
redshift_conn.commit()

# Cleanup
oracle_cursor.close()
oracle_conn.close()
redshift_cursor.close()
redshift_conn.close()
os.remove(local_csv)

print("PeopleSoft ETL complete.")
