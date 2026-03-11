import pandas as pd
from pathlib import Path
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)


class FileProcessor:
    
    def process_file(self, file_path: Path) -> Dict[str, Any]:
        try:
            if file_path.suffix.lower() == '.csv':
                df = pd.read_csv(file_path)
            elif file_path.suffix.lower() in ['.xlsx', '.xls']:
                df = pd.read_excel(file_path)
            else:
                raise ValueError(f"Unsupported file type: {file_path.suffix}")
            
            if df.empty:
                raise ValueError("File is empty")
            
            summary = {
                "total_rows": len(df),
                "columns": df.columns.tolist(),
                "data_preview": df.head(10).to_dict(orient='records'),
                "statistics": self._calculate_statistics(df),
                "raw_data_sample": df.to_dict(orient='records')[:50]
            }
            
            logger.info(f"Successfully processed file with {len(df)} rows")
            return summary
            
        except Exception as e:
            logger.error(f"Error processing file: {str(e)}")
            raise ValueError(f"Failed to process file: {str(e)}")
    
    def _calculate_statistics(self, df: pd.DataFrame) -> Dict[str, Any]:
        stats = {}
        
        try:
            numeric_cols = df.select_dtypes(include=['number']).columns
            for col in numeric_cols:
                stats[col] = {
                    "sum": float(df[col].sum()),
                    "mean": float(df[col].mean()),
                    "min": float(df[col].min()),
                    "max": float(df[col].max()),
                    "count": int(df[col].count())
                }
            
            categorical_cols = df.select_dtypes(include=['object']).columns
            for col in categorical_cols:
                value_counts = df[col].value_counts().head(10).to_dict()
                stats[col] = {
                    "unique_values": int(df[col].nunique()),
                    "top_values": {str(k): int(v) for k, v in value_counts.items()}
                }
            
        except Exception as e:
            logger.warning(f"Error calculating statistics: {str(e)}")
        
        return stats
