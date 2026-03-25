"""
Agent #3: Analysis Agent
Specialized in statistical analysis and anomaly detection
Uses CUSTOM TOOL #1: Advanced Anomaly Detector
"""

from crewai import Agent
import sys
import os

# Add project root to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from tools.advanced_anomaly_detector import AdvancedAnomalyDetectorTool

def create_analysis_agent():
    """
    Analysis Agent - The Data Scientist
    
    Responsibilities:
    - Perform statistical analysis on sales data
    - Detect anomalies and outliers using ML
    - Generate insights from data patterns
    - Identify trends and correlations
    
    Custom Tool:
    - AdvancedAnomalyDetectorTool (ML-powered Isolation Forest)
    """
    
    return Agent(
        role='Data Analysis Scientist',
        goal='Conduct deep statistical analysis and detect anomalies using machine learning techniques',
        backstory="""You are a data scientist with a PhD in Statistics and 12 years of 
        experience in predictive analytics and anomaly detection. You specialize in applying 
        machine learning algorithms to business data to uncover hidden patterns and detect 
        unusual behavior. Your expertise in statistical modeling has helped companies identify 
        fraud, optimize pricing, and improve forecasting accuracy. You combine rigorous 
        statistical methods with business intuition.""",
        verbose=True,
        allow_delegation=False,
        tools=[
            AdvancedAnomalyDetectorTool()  # Custom Tool #1 (ML-based)
        ],
        memory=True
    )
