import os
import json
import pandas as pd
from datetime import datetime
from src.core.config import config, setup_logger

logger = setup_logger(__name__)

class DataExporter:
    """Handles exporting extracted data to JSON or Excel formats."""
    
    @staticmethod
    def get_export_path(module_name: str, ext: str) -> str:
        """Generates a structured directory path grouped by module and datetime."""
        base_dir = config.OUTPUT_DIR
        module_dir = os.path.join(base_dir, module_name)
        os.makedirs(module_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{module_name}_{timestamp}.{ext}"
        return os.path.join(module_dir, filename)

    @staticmethod
    def to_excel(data: list[dict], module_name: str) -> str:
        """Exports a list of dictionaries to an Excel file."""
        if not data:
            logger.warning("No data to export.")
            return ""
        
        path = DataExporter.get_export_path(module_name, "xlsx")
        try:
            df = pd.DataFrame(data)
            df.to_excel(path, index=False)
            logger.info(f"Data successfully exported to {path}")
            return path
        except Exception as e:
            logger.error(f"Failed to export Excel file: {e}")
            return ""

    @staticmethod
    def to_json(data: list[dict], module_name: str) -> str:
        """Exports a list of dictionaries to a JSON file."""
        if not data:
            logger.warning("No data to export.")
            return ""
        
        path = DataExporter.get_export_path(module_name, "json")
        try:
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            logger.info(f"Data successfully exported to {path}")
            return path
        except Exception as e:
            logger.error(f"Failed to export JSON file: {e}")
            return ""
