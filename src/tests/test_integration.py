import pytest
from testcontainers.minio import MinioContainer
from src.connectors.minio_connector import MinIOConnector
from src.config import Config
from io import BytesIO
from typing import Generator
import time

@pytest.fixture(scope="session")
def config() -> Config:
    return Config(
        minio_endpoint="localhost:9000",
        minio_access_key="minioadmin",
        minio_secret_key="minioadmin123",
        minio_secure=False,
        minio_bucket="test-bucket",
    )

@pytest.fixture(scope="session")
def minio_container() -> Generator[MinioContainer, None, None]:
    container = MinioContainer()
    container.with_exposed_ports(9000)
    container.with_env("MINIO_ROOT_USER", "minioadmin")
    container.with_env("MINIO_ROOT_PASSWORD", "minioadmin123")
    container.with_command("server /data --address :9000")

    with container as minio:
        time.sleep(2)  # espera inicial para subir
        print(f"MinIO running at {minio.get_container_host_ip()}:{minio.get_exposed_port(9000)}")
        yield minio

@pytest.fixture
def minio_connector(minio_container, config):
    config.minio_endpoint = f"{minio_container.get_container_host_ip()}:{minio_container.get_exposed_port(9000)}"
    return MinIOConnector(config)

def test_minio_operations(minio_connector, config, minio_container):
    """Test if we can perform basic MinIO operations"""
    print(f"MinIO Container Status:")
    print(f"  Host IP: {minio_container.get_container_host_ip()}")
    print(f"  API Port: {minio_container.get_exposed_port(9000)}")
    print(f"Config endpoint: {config.minio_endpoint}")
    print(f"Config bucket: {config.minio_bucket}")

    test_file = "test.txt"
    test_content = b"Hello TestContainers!"

    # Ensure bucket exists
    if not minio_connector.client.bucket_exists(config.minio_bucket):
        minio_connector.client.make_bucket(config.minio_bucket)

    # Upload file
    data = BytesIO(test_content)
    minio_connector.put_object(test_file, data, len(test_content))

    # Download and verify content
    downloaded_content = minio_connector.get_object(test_file)
    assert downloaded_content == test_content

def test_minio_data_lake_bucket(minio_connector):
    """Test if the data lake bucket can be accessed with proper prefixes"""
    test_file = "raw/test.csv"
    test_content = b"id,value\n1,test"

    # Upload file to raw prefix
    data = BytesIO(test_content)
    minio_connector.put_object(test_file, data, len(test_content))

    # List objects to verify file exists
    objects = minio_connector.list_objects(prefix="raw/")
    assert any(obj["name"] == test_file for obj in objects)
