"""Dictionary management for spell checking."""
from typing import List, Set, Optional
from pathlib import Path
import json


class DictionaryManager:
    """Manages reference dictionaries for spell checking."""

    def __init__(self):
        """Initialize dictionary manager."""
        self.dictionaries: Dict[str, Set[str]] = {}

    def load_from_file(self, file_path: str, name: str = "default") -> Set[str]:
        """
        Load dictionary from file (JSON or TXT).

        Args:
            file_path: Path to dictionary file
            name: Name to store dictionary under

        Returns:
            Set of dictionary words
        """
        path = Path(file_path)

        if path.suffix == '.json':
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                # Handle different JSON structures
                if isinstance(data, list):
                    words = set(data)
                elif isinstance(data, dict):
                    words = set(data.values()) if data else set()
                else:
                    raise ValueError("JSON must be a list or dict")
        else:  # Assume text file, one word per line
            with open(path, 'r', encoding='utf-8') as f:
                words = set(line.strip() for line in f if line.strip())

        self.dictionaries[name] = words
        return words

    def build_from_values(self, values: List[str], name: str = "auto") -> Set[str]:
        """
        Build dictionary from column values (auto-detect mode).

        Args:
            values: List of values
            name: Name to store dictionary under

        Returns:
            Set of unique values
        """
        # Clean and deduplicate
        words = set(str(v).strip() for v in values if v and str(v).strip())
        self.dictionaries[name] = words
        return words

    def get_dictionary(self, name: str = "default") -> Set[str]:
        """Get dictionary by name."""
        return self.dictionaries.get(name, set())

    def merge_dictionaries(self, names: List[str], new_name: str = "merged") -> Set[str]:
        """Merge multiple dictionaries."""
        merged = set()
        for name in names:
            merged.update(self.dictionaries.get(name, set()))
        self.dictionaries[new_name] = merged
        return merged
