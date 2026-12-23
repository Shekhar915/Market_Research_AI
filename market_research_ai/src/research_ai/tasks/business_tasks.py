from crewai import Task

from market_research_ai.src.research_ai.crews.strategy_crew import strategy_crew
from market_research_ai.src.research_ai.crews.audit_crew import audit_crew
from market_research_ai.src.research_ai.crews.research_crew import research_crew
from market_research_ai.src.research_ai.crews.finacial_crew import financial_crew

# {business_idea} and {target_market} are filled in from the crew kickoff inputs
CONTEXT = "\n\nBusiness idea: {business_idea}\nTarget market: {target_market}"

# task 1 : market research task
market_research_task = Task(
    name="Market research",
    description="Conduct comprehensive market research for the business idea below." + CONTEXT,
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

# task 2 : financial analysis task
financial_analysis_task = Task(
    name="Financial analysis",
    description="Estimate the financials of the business idea below, stating every assumption." + CONTEXT,
    expected_output="""
A structured financial analysis report must contain:

- executive summary
- revenue and profit estimates
- cost structure evaluation
- cash flow and break even analysis
- source urls
""",
    agent=financial_crew,
    context=[market_research_task]
)

# task 3 : marketing strategy task
marketing_strategy_task = Task(
    name="Marketing strategy",
    description="Create a go-to-market strategy for the business idea below." + CONTEXT,
    expected_output="""
A structured strategy report must contain:

- positioning and value proposition
- marketing channels
- pricing approach
- launch plan
- KPIs
- source urls
""",
    agent=strategy_crew,
    context=[market_research_task, financial_analysis_task]
)

# task 4 : business report audit task
business_research_audit_task = Task(
    name="Audit",
    description="Audit the previous reports for the business idea below and give final recommendations." + CONTEXT,
    expected_output="""
A structured audit report must contain:

- summary of findings
- assumptions and unrealistic claims
- recommendations for improvement
- source urls
""",
    agent=audit_crew,
    context=[market_research_task, financial_analysis_task, marketing_strategy_task]
)

ALL_TASKS = [
    market_research_task,
    financial_analysis_task,
    marketing_strategy_task,
    business_research_audit_task,
]
