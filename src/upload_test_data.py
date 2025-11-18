"""Upload test data directly to MinIO."""
from minio import Minio
from datetime import datetime, timedelta
import random
import io


def upload_sample_csv():
    """Upload sample CSV directly to MinIO."""
    # MinIO client
    client = Minio(
        "minio:9000",  # Use container name when running inside Docker
        access_key="minioadmin",
        secret_key="minioadmin123",
        secure=False
    )
    
    bucket = "data-lake"
    
    # Ensure bucket exists
    if not client.bucket_exists(bucket):
        client.make_bucket(bucket)
        print(f"Created bucket: {bucket}")
    
    # Generate sample CSV data
    csv_lines = ["timestamp,value,tag\n"]
    base_time = datetime.now() - timedelta(days=7)
    
    for i in range(100):
        timestamp = (base_time + timedelta(hours=i)).strftime("%Y-%m-%d %H:%M:%S")
        value = round(random.uniform(10, 100), 2)
        tag = random.choice(["sensor_1", "sensor_2", "sensor_3"])
        csv_lines.append(f"{timestamp},{value},{tag}\n")
    
    csv_data = "".join(csv_lines).encode('utf-8')
    
    # Upload multiple test files
    for i in range(3):
        object_name = f"raw/test_data_{i+1}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        client.put_object(
            bucket,
            object_name,
            io.BytesIO(csv_data),
            len(csv_data)
        )
        print(f"Uploaded: {object_name}")
    
    print("\nTest data uploaded successfully!")


if __name__ == "__main__":
    upload_sample_csv()