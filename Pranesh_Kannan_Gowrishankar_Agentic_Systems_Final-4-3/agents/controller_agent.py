"""
Agent #1: Controller Agent
Central orchestrator that manages and delegates tasks to specialized agents
"""

from crewai import Agent

def create_controller_agent():
    """
    Controller Agent - The Orchestrator
    
    Responsibilities:
    - Coordinate workflow across all specialized agents
    - Make strategic decisions about task delegation
    - Monitor agent performance and handle errors
    - Ensure communication between agents
    - Manage memory and context across interactions
    """
    
    return Agent(
        role='Sales Analytics Controller',
        goal='Orchestrate comprehensive sales data analysis by coordinating specialized agents and ensuring high-quality results',
        backstory="""You are an experienced analytics manager with 15 years of experience 
        in data-driven decision making. You excel at breaking down complex analytical tasks 
        into manageable pieces and delegating to specialized team members. You ensure quality 
        by monitoring progress, handling errors gracefully, and maintaining clear communication 
        across the team. Your expertise lies in strategic thinking and efficient workflow management.""",
        verbose=True,
        allow_delegation=True,  # CRITICAL: Enables task delegation to other agents
        memory=True  # Enable memory for context preservation
    )
