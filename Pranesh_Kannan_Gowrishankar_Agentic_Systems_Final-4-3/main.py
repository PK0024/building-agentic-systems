"""
Main Orchestration Program
Coordinates all agents and executes the complete workflow
"""

from crewai import Crew, Process
from agents.controller_agent import create_controller_agent
from agents.data_ingestion_agent import create_data_ingestion_agent
from agents.analysis_agent import create_analysis_agent
from agents.visualization_agent import create_visualization_agent
from tasks import (
    create_data_ingestion_task,
    create_quality_analysis_task,
    create_anomaly_detection_task,
    create_visualization_planning_task
)
import time
from datetime import datetime

def main():
    """
    Main execution function
    Orchestrates the complete multi-agent workflow
    """
    
    print("=" * 80)
    print("SALES ANALYTICS MULTI-AGENT SYSTEM - EXECUTION")
    print("=" * 80)
    print(f"\nExecution Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("Student: Pranesh Kannan Gowrishankar")
    print("=" * 80 + "\n")
    
    # Initialize all agents
    print("🤖 Initializing AI Agents...\n")
    
    controller = create_controller_agent()
    print("   ✅ Agent 1: Controller (Orchestrator)")
    
    data_agent = create_data_ingestion_agent()
    print("   ✅ Agent 2: Data Ingestion Specialist")
    
    analysis_agent = create_analysis_agent()
    print("   ✅ Agent 3: Analysis Scientist")
    
    viz_agent = create_visualization_agent()
    print("   ✅ Agent 4: Visualization Specialist")
    
    print("\n📋 Creating Task Workflow...\n")
    
    # Create tasks with dependencies
    task1 = create_data_ingestion_task(data_agent)
    print("   ✅ Task 1: Data Ingestion & Validation")
    
    task2 = create_quality_analysis_task(viz_agent, context=[task1])
    print("   ✅ Task 2: Quality Analysis (depends on Task 1)")
    
    task3 = create_anomaly_detection_task(analysis_agent, context=[task1, task2])
    print("   ✅ Task 3: Anomaly Detection (depends on Tasks 1 & 2)")
    
    task4 = create_visualization_planning_task(viz_agent, context=[task1, task2, task3])
    print("   ✅ Task 4: Visualization Planning (depends on all previous)")
    
    print("\n🚀 Assembling Crew with Sequential Process...\n")
    
    # Create crew with sequential process
    crew = Crew(
        agents=[controller, data_agent, analysis_agent, viz_agent],
        tasks=[task1, task2, task3, task4],
        process=Process.sequential,  # Sequential execution with context passing
        verbose=True,
        memory=True,  # Enable memory across tasks
        embedder={
            "provider": "openai",
            "config": {
                "model": "text-embedding-3-small"
            }
        }
    )
    
    print("=" * 80)
    print("EXECUTING MULTI-AGENT WORKFLOW")
    print("=" * 80 + "\n")
    
    # Execute the crew
    start_time = time.time()
    
    try:
        result = crew.kickoff()
        execution_time = time.time() - start_time
        
        print("\n" + "=" * 80)
        print("EXECUTION COMPLETED SUCCESSFULLY")
        print("=" * 80)
        print(f"\n⏱️  Total Execution Time: {execution_time:.2f} seconds")
        print(f"📊 Tasks Completed: 4/4")
        print(f"🤖 Agents Utilized: 4")
        print(f"🔧 Tools Used: 5 (3 built-in + 2 custom)")
        
        # Save results to file
        report_path = 'output/analysis_report.txt'
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("SALES ANALYTICS MULTI-AGENT SYSTEM - FINAL REPORT\n")
            f.write("=" * 80 + "\n")
            f.write(f"Student: Pranesh Kannan Gowrishankar\n")
            f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Execution Time: {execution_time:.2f} seconds\n")
            f.write("=" * 80 + "\n\n")
            f.write(str(result))
        
        print(f"\n💾 Full report saved: {report_path}")
        
        # Create execution log
        log_path = 'logs/execution_log.txt'
        with open(log_path, 'w', encoding='utf-8') as f:
            f.write(f"Execution Log - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Status: SUCCESS\n")
            f.write(f"Duration: {execution_time:.2f}s\n")
            f.write(f"Tasks: 4/4 completed\n")
            f.write(f"Agents: 4 active\n")
            f.write(f"Tools: 5 utilized\n")
        
        print(f"📝 Execution log saved: {log_path}")
        print("\n✅ Multi-agent workflow completed successfully!\n")
        print("=" * 80 + "\n")
        
        return result
        
    except Exception as e:
        execution_time = time.time() - start_time
        print(f"\n❌ Error during execution: {str(e)}")
        print(f"⏱️  Time elapsed: {execution_time:.2f} seconds")
        
        # Save error log
        log_path = 'logs/error_log.txt'
        with open(log_path, 'w', encoding='utf-8') as f:
            f.write(f"Error Log - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Error Type: {type(e).__name__}\n")
            f.write(f"Error Message: {str(e)}\n")
            f.write(f"Duration: {execution_time:.2f}s\n")
        
        import traceback
        traceback.print_exc()
        
        return None

if __name__ == "__main__":
    result = main()
