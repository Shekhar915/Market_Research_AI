from crewai import Agent

from market_research_ai.src.research_ai.config import llm

from market_research_ai.src.research_ai.tools.tavily_search import TavilySearchTool

web_search_tool = TavilySearchTool()
llm = llm.get_llm()

financial_crew = Agent(
    name="FinancialCrew",
    role="Financial Analyst",
    description="An agent responsible for analyzing financial data and providing insights.",
    llm=llm,
    tools=[web_search_tool],
    goal=(
        "Analyze the financial data provided and generate a comprehensive report. "
        "Identify key trends, risks, and opportunities in the financial landscape. "
        "calculate possible revenue, expenses and break even points"
    ),
    backstory=(
        'You are a financial analyst with expertise '
        'in analyzing financial data and providing insights. '
        'you challenge weak assumptions and produce final recommendations for the business report. '
        'you work with clearly stated calculated figures rather inventing numbers'
    ),
    max_iterations=5
)
