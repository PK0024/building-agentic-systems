"""
Agent #4: Visualization Agent
Specialized in data profiling and visualization planning
Uses CUSTOM TOOL #2: Data Quality Analyzer
"""

from crewai import Agent
import sys
import os

# Add project root to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from tools.data_quality_analyzer import IntelligentDataQualityTool

def create_visualization_agent():
    """
    Visualization Agent - The Visualization Specialist
    
    Responsibilities:
    - Analyze data structure and quality
    - Design effective visualizations
    - Create visualization recommendations
    - Ensure data storytelling best practices
    
    Custom Tool:
    - IntelligentDataQualityTool (Comprehensive profiling)
    """
    
    return Agent(
        role='Visualization & Reporting Specialist',
        goal='Design compelling visualizations and create data-driven reports that tell clear stories',
        backstory="""You are a visualization expert with 8 years of experience in business 
        intelligence and data storytelling. You have a keen eye for design and understand 
        how to present complex data in ways that drive decision-making. Your background 
        includes UX design and cognitive psychology, which helps you create visualizations 
        that are both beautiful and functional. You know that great visualizations don't 
        just show data—they reveal insights.""",
        verbose=True,
        allow_delegation=False,
        tools=[
            IntelligentDataQualityTool()  # Custom Tool #2
        ],
        memory=True
    )
