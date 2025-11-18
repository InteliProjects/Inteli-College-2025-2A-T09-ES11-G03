"""Transform for employee/person CSV files."""
from typing import Dict, Any, List
import pandas as pd
from src.scripts.base_transform import BaseTransform


class EmployeeTransform(BaseTransform):
    """Transform employee data with calculated fields and formatting."""
    
    @property
    def priority(self) -> int:
        """High priority for employee data."""
        return 100
    
    def matches_structure(self, columns: List[str]) -> bool:
        """
        Match CSV with employee/person structure.
        
        Args:
            columns: List of column names
            
        Returns:
            True if this looks like employee data
        """
        columns_lower = [c.lower() for c in columns]
        
        # Check for employee-like columns
        employee_indicators = ['nome', 'name', 'salario', 'salary', 'idade', 'age']
        matches = sum(1 for ind in employee_indicators if ind in columns_lower)
        
        return matches >= 2  # Need at least 2 employee-related columns
    
    def transform_row(self, row: pd.Series) -> Dict[str, Any]:
        """
        Transform employee row with computed fields only.
        
        Args:
            row: Pandas Series representing one row
            
        Returns:
            Computed employee data dictionary
        """
        result = {
            "type": "employee",
            "id": None,
            "name": None,
            "monthly_salary": None,
            "annual_salary": None,
            "salary_bracket": None,
            "age": None,
            "age_group": None,
            "location": None,
            "region": None
        }
        
        # Extract ID if present
        if 'id' in row.index and pd.notna(row['id']):
            result["id"] = int(row['id']) if not hasattr(row['id'], 'item') else row['id'].item()
        
        # Extract name
        for col in ['nome', 'name']:
            if col in row.index and pd.notna(row[col]):
                result["name"] = str(row[col])
                break
        
        # Process salary if present
        salary_col = None
        for col in ['salario', 'salary']:
            if col in row.index and pd.notna(row[col]):
                salary_col = col
                break
        
        if salary_col:
            salary = float(row[salary_col])
            result["monthly_salary"] = salary
            result["annual_salary"] = salary * 12
            result["salary_bracket"] = self._get_salary_bracket(salary)
        
        # Process age if present
        age_col = None
        for col in ['idade', 'age']:
            if col in row.index and pd.notna(row[col]):
                age_col = col
                break
        
        if age_col:
            age = int(row[age_col])
            result["age"] = age
            result["age_group"] = self._get_age_group(age)
        
        # Process location if present
        city_col = None
        for col in ['cidade', 'city']:
            if col in row.index and pd.notna(row[col]):
                city_col = col
                result["location"] = str(row[col])
                result["region"] = self._get_region(str(row[col]))
                break
        
        # Remove None values for cleaner JSON
        result = {k: v for k, v in result.items() if v is not None}
        
        return result
    
    def _get_salary_bracket(self, salary: float) -> str:
        """Categorize salary into brackets."""
        if salary < 3000:
            return "entry_level"
        elif salary < 5000:
            return "mid_level"
        elif salary < 8000:
            return "senior_level"
        else:
            return "executive_level"
    
    def _get_age_group(self, age: int) -> str:
        """Categorize age into groups."""
        if age < 25:
            return "junior"
        elif age < 35:
            return "mid_career"
        elif age < 45:
            return "senior"
        else:
            return "veteran"
    
    def _get_region(self, city: str) -> str:
        """Map city to region (simplified for Brazil)."""
        city_lower = city.lower()
        if "são paulo" in city_lower or "campinas" in city_lower:
            return "southeast"
        elif "rio" in city_lower:
            return "southeast"
        elif "belo horizonte" in city_lower:
            return "southeast"
        elif "porto alegre" in city_lower:
            return "south"
        elif "curitiba" in city_lower:
            return "south"
        else:
            return "other"