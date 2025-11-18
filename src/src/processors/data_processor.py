"""Data processor for various file formats."""
import io
import re
from typing import List, Dict, Any, Optional, Tuple
import pandas as pd
from datetime import datetime, timedelta
import hashlib
from src.logging_config import get_logger


logger = get_logger(__name__)


class ColumnMapper:
    """Map columns flexibly based on patterns."""
    
    # Patterns for column detection (similar to Rust implementation)
    TIMESTAMP_PATTERNS = [
        re.compile(r"(?i)^(timestamp|time|datetime|date|ts|created_at|recorded_at)$"),
    ]
    
    VALUE_PATTERNS = [
        re.compile(r"(?i)^(value|val|measurement|reading|metric|amount|quantity|salario|salary)$"),
    ]
    
    # Removed tag patterns - no longer needed
    
    @classmethod
    def detect_columns(cls, columns: List[str]) -> Tuple[Optional[str], Optional[str]]:
        """Detect timestamp and value columns from headers."""
        timestamp_col = None
        value_col = None
        
        for col in columns:
            col_clean = col.strip()
            
            # Check timestamp patterns
            if not timestamp_col:
                for pattern in cls.TIMESTAMP_PATTERNS:
                    if pattern.match(col_clean):
                        timestamp_col = col
                        logger.debug(f"Found timestamp column: {col}")
                        break
            
            # Check value patterns
            if not value_col:
                for pattern in cls.VALUE_PATTERNS:
                    if pattern.match(col_clean):
                        value_col = col
                        logger.debug(f"Found value column: {col}")
                        break
        
        return timestamp_col, value_col


class DataProcessor:
    """Process various data file formats."""
    
    def __init__(self):
        """Initialize data processor."""
        self.column_mapper = ColumnMapper()
    
    def process_file(self, file_data: bytes, file_name: str) -> List[Dict[str, Any]]:
        """Process a file and return structured data."""
        try:
            file_ext = file_name.lower().split('.')[-1]
            
            if file_ext == 'csv':
                return self._process_csv(file_data)
            elif file_ext in ['xlsx', 'xls']:
                return self._process_excel(file_data, file_ext)
            else:
                logger.warning(f"Unsupported file type: {file_ext}")
                return []
        except Exception as e:
            logger.error(f"Error processing file {file_name}: {e}")
            raise
    
    def _process_csv(self, data: bytes) -> List[Dict[str, Any]]:
        """Process CSV file."""
        try:
            df = pd.read_csv(io.BytesIO(data))
            return self._process_dataframe(df)
        except Exception as e:
            logger.error(f"Error processing CSV: {e}")
            raise
    
    def _process_excel(self, data: bytes, ext: str) -> List[Dict[str, Any]]:
        """Process Excel file."""
        try:
            if ext == 'xlsx':
                df = pd.read_excel(io.BytesIO(data), engine='openpyxl')
            else:  # xls
                df = pd.read_excel(io.BytesIO(data), engine='xlrd')
            return self._process_dataframe(df)
        except Exception as e:
            logger.error(f"Error processing Excel: {e}")
            raise
    
    def _process_dataframe(self, df: pd.DataFrame) -> List[Dict[str, Any]]:
        """Process a pandas DataFrame into structured records using custom scripts."""
        if df.empty:
            return []
        
        import json
        from src.scripts.script_registry import get_registry
        
        # Get the script registry
        registry = get_registry()
        
        # Find matching transform based on CSV structure
        columns = df.columns.tolist()
        transform = registry.find_matching_transform(columns)
        
        if transform:
            logger.info(f"Using transform: {transform.name}")
        else:
            logger.warning("No matching transform found, using default")
        
        records = []
        for idx, row in df.iterrows():
            try:
                # Generate timestamp based on ID or index
                if 'id' in df.columns:
                    timestamp = datetime.now() - timedelta(hours=len(df) - idx)
                else:
                    timestamp = datetime.now() - timedelta(hours=len(df) - idx)
                
                # Apply transformation if found, otherwise use default
                if transform:
                    # Validate row
                    if not transform.validate_row(row):
                        logger.debug(f"Row {idx} failed validation, skipping")
                        continue
                    
                    # Transform row to custom JSON structure
                    json_dict = transform.transform_row(row)
                    
                    # Post-process if needed
                    json_dict = transform.post_process_json(json_dict)
                else:
                    # Fallback to original logic
                    row_dict = {}
                    for col in df.columns:
                        val = row[col]
                        if pd.isna(val):
                            row_dict[col] = None
                        elif isinstance(val, (pd.Timestamp, datetime)):
                            row_dict[col] = val.isoformat()
                        elif hasattr(val, 'item'):
                            row_dict[col] = val.item()
                        else:
                            row_dict[col] = val
                    json_dict = row_dict
                
                # Convert to JSON string for storage
                value_json = json.dumps(json_dict, ensure_ascii=False)
                
                records.append({
                    'timestamp': timestamp,
                    'value': value_json
                })
                
                logger.debug(f"Row {idx} transformed: {value_json[:100]}...")
                
            except Exception as e:
                logger.warning(f"Error processing row {idx}: {e}")
                continue
        
        logger.info(f"Processed {len(records)} records using {transform.name if transform else 'default'}")
        return records
    
    def _parse_timestamp(self, ts_value: Any) -> datetime:
        """Parse various timestamp formats."""
        if pd.isna(ts_value):
            return datetime.now()
        
        if isinstance(ts_value, (pd.Timestamp, datetime)):
            return ts_value
        
        # Try parsing string formats
        if isinstance(ts_value, str):
            try:
                return pd.to_datetime(ts_value)
            except:
                pass
            
            # Try common formats
            formats = [
                "%Y-%m-%d %H:%M:%S",
                "%Y-%m-%dT%H:%M:%S",
                "%Y-%m-%dT%H:%M:%SZ",
                "%d/%m/%Y %H:%M:%S",
                "%m/%d/%Y %H:%M:%S",
            ]
            for fmt in formats:
                try:
                    return datetime.strptime(ts_value, fmt)
                except:
                    continue
        
        # Fallback to current time
        logger.warning(f"Could not parse timestamp: {ts_value}, using current time")
        return datetime.now()
    
    def calculate_file_hash(self, file_data: bytes) -> str:
        """Calculate MD5 hash of file data."""
        return hashlib.md5(file_data).hexdigest()