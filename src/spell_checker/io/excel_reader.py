"""Excel and CSV file reader."""
from typing import Dict, List
from pathlib import Path
import pandas as pd


class ExcelReader:
    """Read and parse Excel/CSV files."""

    def read_file(self, file_path: str) -> pd.DataFrame:
        """
        Read Excel or CSV file.

        Args:
            file_path: Path to file

        Returns:
            DataFrame with file contents
        """
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        if path.suffix.lower() == '.csv':
            return pd.read_csv(file_path)
        elif path.suffix.lower() in ['.xlsx', '.xls']:
            engine = 'openpyxl' if path.suffix == '.xlsx' else 'xlrd'
            return pd.read_excel(file_path, engine=engine)
        else:
            raise ValueError(f"Unsupported file format: {path.suffix}")

    def get_column_values(self, df: pd.DataFrame, column: str) -> List[str]:
        """
        Get unique values from a column.

        Args:
            df: DataFrame
            column: Column name

        Returns:
            List of unique string values (excluding NaN)
        """
        if column not in df.columns:
            raise ValueError(f"Column '{column}' not found in file")

        # Get unique values, convert to string, filter out NaN
        values = df[column].dropna().unique()
        return [str(v).strip() for v in values if v and str(v).strip()]

    def get_all_columns(self, df: pd.DataFrame) -> List[str]:
        """Get list of all column names."""
        return df.columns.tolist()
