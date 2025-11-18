"""ClickHouse connector for database operations."""
from typing import List, Dict, Any, Optional
from clickhouse_driver import Client
import pandas as pd
from datetime import datetime
from src.logging_config import get_logger
from src.config import Config


logger = get_logger(__name__)


class ClickHouseConnector:
    """ClickHouse connector for database operations."""
    
    def __init__(self, config: Config):
        """Initialize ClickHouse client."""
        self.config = config
        # First connect without database to create it
        self.client = Client(
            host=config.clickhouse_host,
            port=config.clickhouse_port,
            user=config.clickhouse_user,
            password=config.clickhouse_password,
            settings={'use_numpy': False}
        )
        self._ensure_database()
        # Now reconnect with the database
        self.client = Client(
            host=config.clickhouse_host,
            port=config.clickhouse_port,
            user=config.clickhouse_user,
            password=config.clickhouse_password,
            database=config.clickhouse_database,
            settings={'use_numpy': False}
        )
        self._ensure_tables()
    
    def _ensure_database(self) -> None:
        """Ensure the database exists."""
        try:
            self.client.execute(f"CREATE DATABASE IF NOT EXISTS {self.config.clickhouse_database}")
            logger.info(f"Ensured database exists: {self.config.clickhouse_database}")
        except Exception as e:
            logger.error(f"Error ensuring database: {e}")
            raise
    
    def _ensure_tables(self) -> None:
        """Ensure required tables exist."""
        try:
            # Create raw_data table with JSON value field
            self.client.execute("""
                CREATE TABLE IF NOT EXISTS raw_data (
                    timestamp DateTime,
                    value String,  -- JSON string containing entire row
                    source_file String,
                    processed_at DateTime DEFAULT now(),
                    row_number UInt32
                ) ENGINE = MergeTree()
                ORDER BY timestamp
                PARTITION BY toYYYYMM(timestamp)
            """)
            
            # Create processed_data table with JSON value field
            self.client.execute("""
                CREATE TABLE IF NOT EXISTS processed_data (
                    id UUID DEFAULT generateUUIDv4(),
                    timestamp DateTime,
                    value String,  -- JSON string containing entire row
                    source_file String,
                    file_hash String,
                    processed_at DateTime DEFAULT now()
                ) ENGINE = MergeTree()
                ORDER BY timestamp
                PARTITION BY toYYYYMM(timestamp)
            """)
            
            # Create file_processing_log table (enhanced like Rust)
            self.client.execute("""
                CREATE TABLE IF NOT EXISTS file_processing_log (
                    id UUID DEFAULT generateUUIDv4(),
                    file_name String,
                    file_hash String,
                    processed_at DateTime DEFAULT now(),
                    rows_processed UInt32,
                    rows_failed UInt32 DEFAULT 0,
                    processing_time_ms UInt64 DEFAULT 0,
                    status String,
                    error_message Nullable(String)
                ) ENGINE = MergeTree()
                ORDER BY processed_at
                PARTITION BY toYYYYMM(processed_at)
            """)
            
            logger.info("Ensured all tables exist")
        except Exception as e:
            logger.error(f"Error ensuring tables: {e}")
            raise
    
    def insert_raw_data(self, data: List[Dict[str, Any]], source_file: str) -> int:
        """Insert raw data into ClickHouse."""
        try:
            if not data:
                return 0
            
            # Prepare data for insertion
            rows = []
            for i, row in enumerate(data):
                rows.append((
                    # row['timestamp'],
                    # str(row['value']),  # Now storing JSON string
                    datetime.utcnow(),
                    str(row),
                    source_file,
                    datetime.now(),
                    i
                ))
            
            # Batch insert
            self.client.execute(
                """INSERT INTO raw_data 
                   (timestamp, value, source_file, processed_at, row_number) 
                   VALUES""",
                rows
            )
            
            logger.info(f"Inserted {len(rows)} rows from {source_file}")
            return len(rows)
        except Exception as e:
            logger.error(f"Error inserting raw data: {e}")
            raise
    
    def insert_processed_data(self, data: pd.DataFrame, source_file: str, file_hash: str) -> int:
        """Insert processed data (now with JSON values)."""
        try:
            if data.empty:
                return 0
            
            # Add source file and hash
            data['source_file'] = source_file
            data['file_hash'] = file_hash
            
            # Prepare for insertion (value is already a JSON string)
            rows = []
            for _, row in data.iterrows():
                rows.append((
                    row['timestamp'],
                    str(row['value']),  # JSON string
                    source_file,
                    file_hash
                ))
            
            self.client.execute(
                """INSERT INTO processed_data 
                   (timestamp, value, source_file, file_hash) 
                   VALUES""",
                rows
            )
            
            logger.info(f"Inserted {len(rows)} processed rows")
            return len(rows)
        except Exception as e:
            logger.error(f"Error inserting processed data: {e}")
            raise
    
    def log_file_processing(self, file_name: str, file_hash: str, rows_processed: int, 
                           status: str = "success", error_message: Optional[str] = None) -> None:
        """Log file processing status."""
        try:
            self.client.execute(
                """INSERT INTO file_processing_log 
                   (file_name, file_hash, processed_at, rows_processed, status, error_message) 
                   VALUES""",
                [(file_name, file_hash, datetime.now(), rows_processed, status, error_message)]
            )
            logger.info(f"Logged processing for {file_name}: {status}")
        except Exception as e:
            logger.error(f"Error logging file processing: {e}")
    
    def is_file_processed(self, file_hash: str) -> bool:
        """Check if a file has already been processed."""
        try:
            result = self.client.execute(
                "SELECT count(*) FROM file_processing_log WHERE file_hash = %(hash)s AND status = 'success'",
                {'hash': file_hash}
            )
            return result[0][0] > 0
        except Exception as e:
            logger.error(f"Error checking file processing status: {e}")
            return False
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get processing statistics."""
        try:
            stats = {}
            
            # Total raw records
            result = self.client.execute("SELECT count(*) FROM raw_data")
            stats['total_raw_records'] = result[0][0]
            
            # Total processed records
            result = self.client.execute("SELECT count(*) FROM processed_data")
            stats['total_processed_records'] = result[0][0]
            
            # Files processed
            result = self.client.execute("SELECT count(*) FROM file_processing_log WHERE status = 'success'")
            stats['files_processed'] = result[0][0]
            
            # Recent records (no anomaly score in new schema)
            result = self.client.execute("""
                SELECT count(*) 
                FROM processed_data 
                WHERE processed_at > now() - INTERVAL 1 DAY
            """)
            stats['recent_anomalies'] = result[0][0]
            
            return stats
        except Exception as e:
            logger.error(f"Error getting statistics: {e}")
            return {}
    
    def execute_query(self, query: str) -> List[Any]:
        """Execute a custom query."""
        try:
            return self.client.execute(query)
        except Exception as e:
            logger.error(f"Error executing query: {e}")
            raise