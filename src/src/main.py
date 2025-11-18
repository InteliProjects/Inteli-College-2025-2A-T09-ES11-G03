"""Main entry point for the ETL pipeline."""
import os
import sys
import asyncio
from typing import Optional
import time
from prefect import serve

from src.config import get_config
from src.logging_config import init_logging, get_logger
from src.flows.etl_flow import etl_pipeline, continuous_etl_pipeline


def main():
    """Main function to run the ETL pipeline."""
    # Load configuration
    config = get_config()
    
    # Initialize logging
    init_logging(config.log_level)
    logger = get_logger(__name__)
    
    # Check run mode
    scheduled_mode = os.getenv("SCHEDULED_MODE", "false").lower() == "true"
    continuous_mode = os.getenv("CONTINUOUS_MODE", "true").lower() == "true"
    
    logger.info("=" * 60)
    logger.info("ETL Pipeline Starting")
    logger.info(f"MinIO Endpoint: {config.minio_endpoint}")
    logger.info(f"MinIO Bucket: {config.minio_bucket}")
    logger.info(f"ClickHouse Host: {config.clickhouse_host}:{config.clickhouse_port}")
    logger.info(f"Database: {config.clickhouse_database}")
    logger.info(f"Watch Prefix: {config.watch_prefix}")
    logger.info(f"Watch Suffixes: {config.watch_suffixes}")
    logger.info("=" * 60)
    
    if scheduled_mode:
        logger.info("Running in SCHEDULED mode with Prefect")
        
        # Create deployment for scheduled runs
        deployment = etl_pipeline.to_deployment(
            name="etl-scheduled",
            cron="*/5 * * * *",  # Run every 5 minutes
            tags=["etl", "scheduled"]
        )
        
        # Serve the deployment
        serve(deployment)
        
    elif continuous_mode:
        logger.info("Running in CONTINUOUS mode")
        
        # Run continuous pipeline with interval
        interval = int(os.getenv("POLL_INTERVAL", "60"))
        continuous_etl_pipeline(interval_seconds=interval)
        
    else:
        logger.info("Running SINGLE execution")
        
        # Run once
        result = etl_pipeline()
        logger.info(f"Pipeline result: {result}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        logger = get_logger(__name__)
        logger.info("Pipeline interrupted by user")
        sys.exit(0)
    except Exception as e:
        logger = get_logger(__name__)
        logger.error(f"Pipeline failed: {e}")
        sys.exit(1)