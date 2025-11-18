"""Default transformation for generic CSV files."""
from typing import Dict, Any, List
import pandas as pd
from src.scripts.base_transform import BaseTransform


class DefaultTransform(BaseTransform):
    """Default transformation that converts all columns to JSON."""
    
    @property
    def priority(self) -> int:
        """Lowest priority - used as fallback."""
        return -1000
    
    def matches_structure(self, columns: List[str]) -> bool:
        """
        Always matches - this is the fallback transform.
        
        Args:
            columns: List of column names
            
        Returns:
            Always True
        """
        return True
    
    def transform_row(self, row: pd.Series) -> Dict[str, Any]:
        """
        Transform row to simple JSON with all fields.
        
        Args:
            row: Pandas Series representing one row
            
        Returns:
            Dictionary with all row data
        """
        result = {}
        
        for col in row.index:
            val = row[col]
            # Handle NaN and special types
            if pd.isna(val):
                result[col] = None
            elif hasattr(val, 'item'):  # numpy types
                result[col] = val.item()
            else:
                result[col] = val
        
        return result