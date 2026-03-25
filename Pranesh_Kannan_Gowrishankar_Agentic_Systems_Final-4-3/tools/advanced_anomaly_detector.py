from crewai_tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest

class AnomalyDetectionInput(BaseModel):
    file_path: str = Field(..., description="Path to CSV file")
    column_name: str = Field(..., description="Column to analyze")

class AdvancedAnomalyDetectorTool(BaseTool):
    name: str = "advanced_anomaly_detector"
    description: str = "Detect anomalies using ML"
    args_schema: Type[BaseModel] = AnomalyDetectionInput

    def _run(self, file_path: str, column_name: str) -> str:
        try:
            df = pd.read_csv(file_path)
            data = df[column_name].dropna().values.reshape(-1, 1)
            
            detector = IsolationForest(contamination=0.05, random_state=42)
            predictions = detector.fit_predict(data)
            anomalies = df[df[column_name].notna()].iloc[predictions == -1]
            
            stats = {
                'total': len(data),
                'anomalies': len(anomalies),
                'mean': data.mean(),
                'median': np.median(data),
                'std': data.std()
            }
            
            result = f"""
ANOMALY DETECTION REPORT - {column_name.upper()}
Total Records: {stats['total']:,}
Anomalies Found: {stats['anomalies']} ({stats['anomalies']/stats['total']*100:.2f}%)
Algorithm: Isolation Forest

Statistics:
  Mean: ${stats['mean']:.2f}
  Median: ${stats['median']:.2f}
  Std Dev: ${stats['std']:.2f}

Top Anomalies: {anomalies[column_name].tolist()[:5]}
"""
            return result
        except Exception as e:
            return f"Error: {e}"
