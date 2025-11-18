"""Transform for sensor/IoT data CSV files."""
from typing import Dict, Any, List
import pandas as pd
from datetime import datetime
from src.scripts.base_transform import BaseTransform


class SensorTransform(BaseTransform):
    """Transform sensor data with statistics and alerts."""
    
    @property
    def priority(self) -> int:
        """Medium priority for sensor data."""
        return 50
    
    def matches_structure(self, columns: List[str]) -> bool:
        """
        Match CSV with sensor/IoT structure.
        
        Args:
            columns: List of column names
            
        Returns:
            True if this looks like sensor data
        """
        columns_lower = [c.lower() for c in columns]
        
        # Check for sensor-like columns
        sensor_indicators = ['sensor', 'value', 'reading', 'measurement', 'device', 'temperature', 'humidity', 'pressure']
        time_indicators = ['timestamp', 'time', 'datetime']
        
        has_sensor = any(ind in columns_lower for ind in sensor_indicators)
        has_time = any(ind in columns_lower for ind in time_indicators)
        
        return has_sensor or (has_time and 'value' in columns_lower)
    
    def transform_row(self, row: pd.Series) -> Dict[str, Any]:
        """
        Transform sensor row with computed fields only.
        
        Args:
            row: Pandas Series representing one row
            
        Returns:
            Processed sensor data dictionary
        """
        result = {
            "type": "sensor",
            "sensor_id": None,
            "value": None,
            "status": None,
            "reading_time": None,
            "location": None,
            "alert": None
        }
        
        # Extract sensor ID
        for col in ['sensor', 'device', 'sensor_id', 'device_id']:
            if col in row.index and pd.notna(row[col]):
                result["sensor_id"] = str(row[col])
                break
        
        # Extract and process value
        value = None
        for col in ['value', 'reading', 'measurement']:
            if col in row.index and pd.notna(row[col]):
                try:
                    value = float(row[col])
                    result["value"] = value
                    result["status"] = self._get_value_status(value)
                    
                    # Set alert if needed
                    if value > 100:
                        result["alert"] = f"HIGH: {value}"
                    elif value < 10:
                        result["alert"] = f"LOW: {value}"
                    break
                except:
                    pass
        
        # Extract timestamp
        for col in ['timestamp', 'time', 'datetime']:
            if col in row.index and pd.notna(row[col]):
                result["reading_time"] = str(row[col])
                break
        
        # Extract location if present
        for col in ['location', 'place', 'site']:
            if col in row.index and pd.notna(row[col]):
                result["location"] = str(row[col])
                break
        
        # Remove None values for cleaner JSON
        result = {k: v for k, v in result.items() if v is not None}
        
        return result
    
    def _get_value_status(self, value: float) -> str:
        """Categorize sensor value."""
        if value < 20:
            return "low"
        elif value < 80:
            return "normal"
        else:
            return "high"