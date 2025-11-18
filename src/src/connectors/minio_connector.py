"""MinIO connector for object storage operations."""
import io
from io import BytesIO
from typing import List, Optional, BinaryIO, Dict, Any
from minio import Minio
from minio.error import S3Error
import pandas as pd
from datetime import datetime
import hashlib
from src.logging_config import get_logger
from src.config import Config


logger = get_logger(__name__)


class MinIOConnector:
    """MinIO connector for object storage operations."""
    
    def __init__(self, config: Config):
        """Initialize MinIO client."""
        self.config = config
        self.client = Minio(
            config.minio_endpoint,
            access_key=config.minio_access_key,
            secret_key=config.minio_secret_key,
            secure=config.minio_secure
        )
        self.bucket = config.minio_bucket
        self._ensure_bucket()
    
    def _ensure_bucket(self) -> None:
        """Ensure the bucket exists."""
        try:
            if not self.client.bucket_exists(self.bucket):
                self.client.make_bucket(self.bucket)
                for folder in ["raw/", "processed/"]:
                    self.client.put_object(self.bucket, folder, BytesIO(b""), 0)
                logger.info(f"Created bucket: {self.bucket}")
            else:
                logger.info(f"Bucket exists: {self.bucket}")
        except S3Error as e:
            logger.error(f"Error ensuring bucket: {e}")
            raise
    
    def list_objects(self, prefix: str = "", recursive: bool = True) -> List[Dict[str, Any]]:
        """List objects in the bucket."""
        try:
            objects = []
            for obj in self.client.list_objects(self.bucket, prefix=prefix, recursive=recursive):
                objects.append({
                    "name": obj.object_name,
                    "size": obj.size,
                    "last_modified": obj.last_modified,
                    "etag": obj.etag,
                    "is_dir": obj.is_dir
                })
            return objects
        except S3Error as e:
            logger.error(f"Error listing objects: {e}")
            raise
    
    def get_object(self, object_name: str) -> bytes:
        """Get an object from MinIO."""
        try:
            response = self.client.get_object(self.bucket, object_name)
            data = response.read()
            response.close()
            response.release_conn()
            return data
        except S3Error as e:
            logger.error(f"Error getting object {object_name}: {e}")
            raise
    
    def put_object(self, object_name: str, data: BinaryIO, length: int) -> None:
        """Put an object to MinIO."""
        try:
            self.client.put_object(
                self.bucket,
                object_name,
                data,
                length
            )
            logger.info(f"Uploaded object: {object_name}")
        except S3Error as e:
            logger.error(f"Error putting object {object_name}: {e}")
            raise
    
    def delete_object(self, object_name: str) -> None:
        """Delete an object from MinIO."""
        try:
            self.client.remove_object(self.bucket, object_name)
            logger.info(f"Deleted object: {object_name}")
        except S3Error as e:
            logger.error(f"Error deleting object {object_name}: {e}")
            raise
    
    def move_object(self, source: str, destination: str) -> None:
        """Move an object within the bucket."""
        try:
            from minio.commonconfig import CopySource
            # Copy object to new location
            copy_source = CopySource(self.bucket, source)
            self.client.copy_object(
                self.bucket,
                destination,
                copy_source
            )
            # Delete original
            self.delete_object(source)
            logger.info(f"Moved object from {source} to {destination}")
        except S3Error as e:
            logger.error(f"Error moving object from {source} to {destination}: {e}")
            raise
    
    def get_unprocessed_files(self) -> List[str]:
        """Get list of unprocessed files from raw/ directory."""
        raw_files = []
        processed_files = set()
        
        
        
        # Get files from raw/
        for obj in self.list_objects(prefix=self.config.watch_prefix):
            if not obj["is_dir"] and any(obj["name"].endswith(suffix) for suffix in self.config.watch_suffixes):
                raw_files.append(obj["name"])
        
        # Get already processed files
        for obj in self.list_objects(prefix="processed/"):
            if not obj["is_dir"]:
                # Extract original filename from processed path
                # Format: processed/YYYY-MM-DD/original_filename_hash.ext
                parts = obj["name"].split("/")
                if len(parts) >= 3:
                    processed_files.add(parts[-1])
        
        # Filter out already processed files
        unprocessed = []
        for raw_file in raw_files:
            file_hash = hashlib.md5(raw_file.encode()).hexdigest()[:8]
            filename = raw_file.split("/")[-1]
            processed_name = f"{filename}_{file_hash}"
            
            if not any(processed_name in pf for pf in processed_files):
                unprocessed.append(raw_file)
        
        return unprocessed
    
    def mark_as_processed(self, object_name: str) -> None:
        """Move file to processed directory with timestamp."""
        try:
            today = datetime.now().strftime("%Y-%m-%d")
            filename = object_name.split("/")[-1]
            file_hash = hashlib.md5(object_name.encode()).hexdigest()[:8]
            destination = f"processed/{today}/{filename}_{file_hash}"
            
            self.move_object(object_name, destination)
            logger.info(f"Marked as processed: {object_name} -> {destination}")
        except Exception as e:
            logger.error(f"Error marking file as processed: {e}")
            raise