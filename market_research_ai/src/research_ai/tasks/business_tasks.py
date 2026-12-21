import crewai import Task

from market_research_ai.src.research_ai.crews.strategy_crew import research_crew 
from market_research_ai.src.research_ai.crews.audit_crew import audit_crew
from market_research_ai.src.research_ai.crews.research_crew import research_crew as research_crew_task
from market_research_ai.src.research_ai.crews.finacial_crew import financial_crew

# task 1 : market research task
market_research_task = Task(
    description="Conduct comprehensive market research on the given topic.",
    expected_output=""" 

A structured market research report must contain:

- industry overview
- target customer analysis
- competitive landscape
- current market trends
- customers problems and needs
- source urls

""",
    agent=research_crew
)

# task 2 : business research task
business_research_task = Task(
    description="Conduct comprehensive business research on the given topic.",
    expected_output="""
A structured business research report must contain:

- executive summary
- market analysis
- financial performance
- strategic initiatives
- risk assessment
- source urls

""",
    agent=financial_crew
)

# task 3 : business research audit task
business_research_audit_task = Task(
    description="Audit the business research report and provide a summary of the findings.",
    expected_output="""
A structured audit report must contain:

- summary of findings
- identified issues
- recommendations for improvement
- source urls

""",
    agent=audit_crew
)

# task 4 : financial analysis task
financial_analysis_task = Task(
    description="Analyze the financial data provided and generate a comprehensive report.",
    expected_output="""
A structured financial analysis report must contain:

- executive summary
- financial performance metrics
- revenue and profit analysis
- cost structure evaluation
- cash flow analysis
- source urls

""",
    agent=financial_crew
)
