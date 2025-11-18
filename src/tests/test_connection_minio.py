import pytest
from minio import Minio
from io import BytesIO

@pytest.fixture
def minio_client():
    client = Minio(
        "localhost:9001",  
        access_key="minioadmin",
        secret_key="minioadmin123",
        secure=False,
    )
    return client


def test_minio_put_get(minio_client):
    print("po")
    bucket = "data-lake"
    if not minio_client.bucket_exists(bucket):
        minio_client.make_bucket(bucket)

    # Upload de objeto
    data = b"teste integracao minio"
    minio_client.put_object(
        bucket, "teste.txt", BytesIO(data), length=len(data)
    )

    # Download e validação
    response = minio_client.get_object(bucket, "teste.txt")
    content = response.read()
    response.close()
    response.release_conn()

    assert content == data