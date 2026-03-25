"""
Agent #2: Data Ingestion Agent
Uses 3 BUILT-IN TOOLS from CrewAI
"""

from crewai import Agent
from crewai_tools import FileReadTool, DirectoryReadTool, ScrapeWebsiteTool

def create_data_ingestion_agent():
    return Agent(
        role='Data Ingestion Specialist',
        goal='Load, validate, and prepare sales data with rigorous quality checks',
        backstory="""You are a meticulous data engineer with expertise in ETL pipelines.""",
        verbose=True,
        allow_delegation=False,
        tools=[
            FileReadTool(),
            DirectoryReadTool(directory='./data'),
            ScrapeWebsiteTool()
        ],
        memory=True
    )
