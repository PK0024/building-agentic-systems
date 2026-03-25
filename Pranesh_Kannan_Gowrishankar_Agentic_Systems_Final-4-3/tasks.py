"""
Task Definitions with Memory Management and Feedback Loops
Each task includes context, expected outputs, and success criteria
"""

from crewai import Task

def create_data_ingestion_task(agent):
    """
    Task 1: Data Loading and Validation
    Assigned to: Data Ingestion Agent
    Uses: 3 Built-in Tools
    """
    
    return Task(
        description="""
        Load and validate the sales data from 'data/sales_data.csv'.
        
        STEP-BY-STEP PROCESS:
        1. Use DirectoryReadTool to verify the data directory exists and list files
        2. Use FileReadTool to load the CSV file
        3. Validate data structure and identify any quality issues
        4. Report on:
           - Total number of records
           - Date range covered
           - Columns present
           - Any missing values or anomalies
           - Data types and formats
        
        QUALITY CHECKS:
        - Ensure all required columns are present
        - Check for completely empty rows or columns
        - Identify any obvious formatting issues
        - Verify date ranges are logical
        
        EXPECTED OUTPUT FORMAT:
        - Clear summary of dataset characteristics
        - List of any data quality concerns
        - Recommendations for handling issues
        """,
        agent=agent,
        expected_output="Comprehensive data validation report with statistics and quality assessment"
    )

def create_quality_analysis_task(agent, context):
    """
    Task 2: Data Quality Analysis
    Assigned to: Visualization Agent (using quality tool)
    Uses: Custom Tool #2
    Depends on: Task 1 output
    """
    
    return Task(
        description="""
        Perform comprehensive data quality analysis on 'data/sales_data.csv'.
        
        BUILD ON PREVIOUS FINDINGS:
        - Review the data validation report from the ingestion phase
        - Use the IntelligentDataQualityTool to perform deep quality assessment
        
        ANALYSIS REQUIREMENTS:
        1. Run comprehensive quality analysis
        2. Identify all data quality issues:
           - Missing values by column
           - Duplicate records
           - Outliers in numerical columns
           - Data type inconsistencies
        3. Calculate overall quality score
        4. Provide specific recommendations for each issue
        
        MEMORY INTEGRATION:
        - Reference findings from previous task
        - Build comprehensive understanding of data state
        
        EXPECTED OUTPUT:
        - Detailed quality report with scores
        - Prioritized list of issues
        - Actionable recommendations
        """,
        agent=agent,
        expected_output="Detailed data quality assessment with scores and actionable recommendations",
        context=context  # Receives output from previous task
    )

def create_anomaly_detection_task(agent, context):
    """
    Task 3: Anomaly Detection and Statistical Analysis
    Assigned to: Analysis Agent
    Uses: Custom Tool #1 (ML-powered)
    Depends on: Task 1 and Task 2 outputs
    """
    
    return Task(
        description="""
        Perform advanced anomaly detection and statistical analysis on sales data.
        
        CONTEXT FROM PREVIOUS TASKS:
        - Data has been loaded and validated
        - Quality issues have been identified
        - Now perform deep ML-based analysis
        
        ANALYSIS STEPS:
        1. Use AdvancedAnomalyDetectorTool on the 'price' column
           - File: 'data/sales_data.csv'
           - Column: 'price'
           - Identify outliers and anomalies
        
        2. Perform statistical analysis:
           - Calculate total revenue
           - Analyze sales by product
           - Analyze sales by region
           - Identify trends over time
           - Calculate key metrics (mean, median, std dev)
        
        3. Investigate anomalies:
           - Are they data errors or legitimate extreme values?
           - What patterns exist in outlier transactions?
           - Regional or product-specific anomaly patterns?
        
        FEEDBACK LOOP:
        - Cross-reference anomalies with quality issues identified earlier
        - Provide insights on whether anomalies are errors or business opportunities
        
        EXPECTED OUTPUT:
        - ML-based anomaly report with statistics
        - Business insights from the analysis
        - Recommendations for handling anomalies
        """,
        agent=agent,
        expected_output="Comprehensive anomaly detection report with ML insights and statistical analysis",
        context=context  # Receives outputs from previous tasks
    )

def create_visualization_planning_task(agent, context):
    """
    Task 4: Visualization Planning and Reporting
    Assigned to: Visualization Agent
    Uses: Context from all previous tasks
    Final task in the workflow
    """
    
    return Task(
        description="""
        Design comprehensive visualization strategy based on all previous analysis.
        
        SYNTHESIZE ALL FINDINGS:
        - Data validation results
        - Quality assessment scores
        - Anomaly detection findings
        - Statistical insights
        
        VISUALIZATION PLANNING:
        Create a detailed plan for 4 key visualizations:
        
        1. PRODUCT PERFORMANCE BAR CHART:
           - X-axis: Products
           - Y-axis: Total Revenue
           - Purpose: Compare product performance
           - Highlight: Top and bottom performers
        
        2. REGIONAL DISTRIBUTION PIE CHART:
           - Segments: Sales regions (North, South, East, West)
           - Values: Revenue or transaction count
           - Purpose: Show market distribution
        
        3. TIME SERIES LINE CHART:
           - X-axis: Date (daily or weekly aggregation)
           - Y-axis: Revenue
           - Purpose: Identify trends and seasonality
           - Highlight: Any anomalous periods
        
        4. PRODUCT-REGION HEATMAP:
           - Rows: Products
           - Columns: Regions
           - Values: Revenue (color-coded)
           - Purpose: Identify regional product preferences
        
        REPORT STRUCTURE:
        - Executive summary of key findings
        - Data quality status
        - Top 3 business insights
        - Anomaly impact assessment
        - Recommendations for action
        
        MEMORY & CONTEXT UTILIZATION:
        - Reference specific findings from each previous task
        - Ensure visualizations address identified issues
        - Create cohesive narrative across all analyses
        """,
        agent=agent,
        expected_output="Detailed visualization plan with specifications for 4 charts and comprehensive executive report",
        context=context  # Receives outputs from all previous tasks
    )
