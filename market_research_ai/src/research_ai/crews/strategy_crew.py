from crewai import Agent

from market_research_ai.src.research_ai.config import llm

from market_research_ai.src.research_ai.tools.tavily_search import TavilySearchTool

web_search_tool = TavilySearchTool()
llm = llm.get_llm()

research_crew = Agent(
    name="ResearchCrew",
    role = "Business Research Analyst",
    description="A crew that conducts business research and provides insights.",
    llm=llm,
    tools=[web_search_tool],
    goal = (
        "Conduct comprehensive business research on the given topic. "
        "Identify key trends, risks, and opportunities in the business landscape. "
        "Provide a detailed report kpis with actionable insights. "
    ),
    backstory = (
        'You are a business research analyst with expertise '
        'in conducting thorough research and providing actionable insights. '
        'you challenge weak assumptions and produce final recommendations for the business report. '
    ),
    max_iterations=5
)