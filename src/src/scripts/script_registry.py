"""Registry for managing custom transformation scripts."""
import os
import importlib
import inspect
from typing import List, Optional, Type
from pathlib import Path
from src.scripts.base_transform import BaseTransform
from src.logging_config import get_logger


logger = get_logger(__name__)


class ScriptRegistry:
    """Registry for custom transformation scripts."""
    
    def __init__(self, scripts_dir: str = None):
        """Initialize script registry."""
        self.transforms: List[BaseTransform] = []
        if scripts_dir is None:
            scripts_dir = os.path.dirname(os.path.abspath(__file__))
        self.scripts_dir = Path(scripts_dir)
        self.load_scripts()
    
    def load_scripts(self):
        """Load all transformation scripts from the scripts directory."""
        logger.info(f"Loading scripts from {self.scripts_dir}")
        
        # Get all Python files in the scripts directory
        for script_file in self.scripts_dir.glob("*.py"):
            if script_file.name.startswith("_") or script_file.name in ["base_transform.py", "script_registry.py"]:
                continue
            
            module_name = f"src.scripts.{script_file.stem}"
            
            try:
                # Import the module
                module = importlib.import_module(module_name)
                
                # Find all classes that inherit from BaseTransform
                for name, obj in inspect.getmembers(module):
                    if (inspect.isclass(obj) and 
                        issubclass(obj, BaseTransform) and 
                        obj != BaseTransform):
                        # Instantiate and register the transform
                        transform = obj()
                        self.register_transform(transform)
                        logger.info(f"Loaded transform: {transform.name}")
                        
            except Exception as e:
                logger.error(f"Failed to load script {script_file.name}: {e}")
    
    def register_transform(self, transform: BaseTransform):
        """
        Register a transformation script.
        
        Args:
            transform: Transform instance to register
        """
        self.transforms.append(transform)
        # Sort by priority (higher first)
        self.transforms.sort(key=lambda t: t.priority, reverse=True)
    
    def find_matching_transform(self, columns: List[str]) -> Optional[BaseTransform]:
        """
        Find the first transform that matches the given column structure.
        
        Args:
            columns: List of column names from CSV
            
        Returns:
            Matching transform or None
        """
        logger.debug(f"Finding transform for columns: {columns}")
        
        for transform in self.transforms:
            try:
                if transform.matches_structure(columns):
                    logger.info(f"Matched transform: {transform.name}")
                    return transform
            except Exception as e:
                logger.error(f"Error checking transform {transform.name}: {e}")
        
        logger.warning(f"No matching transform found for columns: {columns}")
        return None
    
    def list_transforms(self) -> List[str]:
        """
        List all registered transforms.
        
        Returns:
            List of transform names
        """
        return [t.name for t in self.transforms]


# Global registry instance
_registry = None


def get_registry() -> ScriptRegistry:
    """Get the global script registry instance."""
    global _registry
    if _registry is None:
        _registry = ScriptRegistry()
    return _registry