from crewai_tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import pandas as pd
import numpy as np

class DataQualityInput(BaseModel):
    file_path: str = Field(..., description="CSV file path")

class IntelligentDataQualityTool(BaseTool):
    name: str = "data_quality_analyzer"
    description: str = "Analyze data quality"
    args_schema: Type[BaseModel] = DataQualityInput

    def _run(self, file_path: str) -> str:
        try:
            df = pd.read_csv(file_path)
            
            # Calculate metrics
            total_rows = len(df)
            missing = df.isnull().sum().sum()
            duplicates = df.duplicated().sum()
            
            # Calculate quality score
            missing_pct = (missing / (total_rows * len(df.columns))) * 100
            dup_pct = (duplicates / total_rows) * 100
            
            quality_score = 100 - (missing_pct * 2) - (dup_pct * 1.5)
            quality_score = max(0, min(100, quality_score))
            
            if quality_score >= 90:
                rating = "EXCELLENT"
            elif quality_score >= 75:
                rating = "GOOD"
            else:
                rating = "FAIR"
            
            result = f"""
DATA QUALITY REPORT
Rows: {total_rows:,} | Columns: {len(df.columns)}
Missing Values: {missing} ({missing_pct:.2f}%)
Duplicates: {duplicates} ({dup_pct:.2f}%)
Quality Score: {quality_score:.1f}/100 - {rating}

Date Range: {df['date'].min()} to {df['date'].max()}
"""
            return result
        except Exception as e:
            return f"Error: {e}"
