"""Configuration module for ETL pipeline."""
import os
from typing import List, Optional
from pydantic_settings import BaseSettings
from pydantic import Field


class Config(BaseSettings):
    """Configuration for the ETL pipeline."""
    
    # MinIO settings
    minio_endpoint: str = Field(default="localhost:9000", env="MINIO_ENDPOINT")
    minio_access_key: str = Field(default="minioadmin", env="MINIO_ACCESS_KEY")
    minio_secret_key: str = Field(default="minioadmin123", env="MINIO_SECRET_KEY")
    minio_bucket: str = Field(default="data-lake", env="MINIO_BUCKET")
    minio_secure: bool = Field(default=False, env="MINIO_SECURE")
    watch_prefix: str = Field(default="raw/", env="WATCH_PREFIX")
    watch_suffixes: List[str] = Field(default_factory=lambda: [".csv", ".xlsx", ".xls"])
    
    # ClickHouse settings
    clickhouse_host: str = Field(default="localhost", env="CLICKHOUSE_HOST")
    clickhouse_port: int = Field(default=9000, env="CLICKHOUSE_PORT")
    clickhouse_http_port: int = Field(default=8123, env="CLICKHOUSE_HTTP_PORT")
    clickhouse_user: str = Field(default="pipeline_user", env="CLICKHOUSE_USER")
    clickhouse_password: str = Field(default="pipeline_pass", env="CLICKHOUSE_PASSWORD")
    clickhouse_database: str = Field(default="pipeline_db", env="CLICKHOUSE_DATABASE")
    
    # Prefect settings
    prefect_api_url: str = Field(default="http://localhost:4200/api", env="PREFECT_API_URL")
    
    # Processing settings
    batch_size: int = Field(default=1000, env="BATCH_SIZE")
    max_retries: int = Field(default=3, env="MAX_RETRIES")
    
    # Logging
    log_level: str = Field(default="INFO", env="LOG_LEVEL")
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"


def get_config() -> Config:
    """Get configuration instance."""
    return Config()