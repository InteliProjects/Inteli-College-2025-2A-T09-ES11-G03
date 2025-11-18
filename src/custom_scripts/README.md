# Custom Script Directory

Place your custom CSV transformation scripts here. They will be automatically loaded by the pipeline.

## How to Create a Custom Script

1. Create a new Python file in this directory (e.g., `my_transform.py`)
2. Import and extend the `BaseTransform` class
3. Implement the required methods:
   - `matches_structure()`: Detect if your script should handle this CSV
   - `transform_row()`: Transform each row into custom JSON

## Example Script

```python
from typing import Dict, Any, List
import pandas as pd
from src.scripts.base_transform import BaseTransform


class MyCustomTransform(BaseTransform):
    """My custom transformation for specific CSV format."""
    
    @property
    def priority(self) -> int:
        """Set priority (higher = checked first)."""
        return 75
    
    def matches_structure(self, columns: List[str]) -> bool:
        """Check if CSV has the columns you expect."""
        required_columns = ['column1', 'column2', 'column3']
        return all(col in columns for col in required_columns)
    
    def transform_row(self, row: pd.Series) -> Dict[str, Any]:
        """Transform the row into your custom JSON structure."""
        return {
            "custom_field": row['column1'],
            "processed_value": float(row['column2']) * 2,
            "metadata": {
                "source": row['column3'],
                "processed": True
            }
        }
    
    def get_tag(self, row: pd.Series) -> str:
        """Define what to use as tag for this row."""
        return row['column1'] if 'column1' in row.index else "default"
```

## Available Transforms

- **EmployeeTransform**: For CSV with employee data (nome, salario, idade, cidade)
- **SensorTransform**: For IoT/sensor data (sensor, value, timestamp)
- **DefaultTransform**: Fallback for any CSV structure

## How Scripts Are Selected

1. Pipeline reads CSV columns
2. Checks each transform's `matches_structure()` method in priority order
3. First matching transform is used
4. If no match, uses DefaultTransform

The pipeline will automatically detect and use your custom script based on the CSV structure!
