"""Test script for the ETL pipeline."""
import io
from datetime import datetime, timedelta
import pandas as pd
from minio import Minio
import random


def create_sample_data():
    """Create sample CSV data."""
    # Generate sample data
    timestamps = []
    values = []
    tags = []
    
    base_time = datetime.now() - timedelta(days=7)
    
    for i in range(100):
        timestamps.append(base_time + timedelta(hours=i))
        values.append(random.uniform(10, 100))
        tags.append(random.choice(["sensor_1", "sensor_2", "sensor_3"]))
    
    df = pd.DataFrame({
        'timestamp': timestamps,
        'value': values,
        'tag': tags
    })
    
    return df


def upload_test_data():
    """Upload test data to MinIO."""
    # MinIO client
    client = Minio(
        "localhost:9000",
        access_key="minioadmin",
        secret_key="minioadmin123",
        secure=False
    )
    
    bucket = "data-lake"
    
    # Ensure bucket exists
    if not client.bucket_exists(bucket):
        client.make_bucket(bucket)
        print(f"Created bucket: {bucket}")
    
    # Create and upload sample CSV files
    for i in range(3):
        df = create_sample_data()
        
        # Convert to CSV
        csv_buffer = io.BytesIO()
        df.to_csv(csv_buffer, index=False)
        csv_data = csv_buffer.getvalue()
        
        # Upload to MinIO
        object_name = f"raw/test_data_{i+1}.csv"
        client.put_object(
            bucket,
            object_name,
            io.BytesIO(csv_data),
            len(csv_data)
        )
        print(f"Uploaded: {object_name}")
    
    # Create Excel file
    df = create_sample_data()
    excel_buffer = io.BytesIO()
    df.to_excel(excel_buffer, index=False, engine='openpyxl')
    excel_data = excel_buffer.getvalue()
    
    client.put_object(
        bucket,
        "raw/test_data.xlsx",
        io.BytesIO(excel_data),
        len(excel_data)
    )
    print("Uploaded: raw/test_data.xlsx")
    
    print("\nTest data uploaded successfully!")
    print("Files are in the 'raw/' directory in MinIO")


if __name__ == "__main__":
    upload_test_data()