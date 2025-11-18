"""Base class for custom CSV transformation scripts."""
from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
import pandas as pd
from src.logging_config import get_logger


logger = get_logger(__name__)


class BaseTransform(ABC):
    """Base class for custom CSV transformations."""
    
    def __init__(self):
        """Initialize transform."""
        self.name = self.__class__.__name__
        self.description = self.__doc__ or "Custom transformation"
    
    @abstractmethod
    def matches_structure(self, columns: List[str]) -> bool:
        """
        Check if this transform matches the CSV structure.
        
        Args:
            columns: List of column names from the CSV
            
        Returns:
            True if this transform should be applied to this CSV structure
        """
        pass
    
    @abstractmethod
    def transform_row(self, row: pd.Series) -> Dict[str, Any]:
        """
        Transform a single row into custom JSON structure.
        
        Args:
            row: Pandas Series representing one row
            
        Returns:
            Dictionary that will be stored as JSON in the value field
        """
        pass
    
    def validate_row(self, row: pd.Series) -> bool:
        """
        Validate if row should be processed (can be overridden).
        
        Args:
            row: Pandas Series representing one row
            
        Returns:
            True if row should be processed
        """
        return True
    
    def post_process_json(self, json_dict: Dict[str, Any]) -> Dict[str, Any]:
        """
        Post-process the JSON before storage (can be overridden).
        
        Args:
            json_dict: Dictionary to be stored as JSON
            
        Returns:
            Modified dictionary
        """
        return json_dict
    
    @property
    def priority(self) -> int:
        """
        Priority for matching (higher = checked first).
        Can be overridden to control matching order.
        """
        return 0