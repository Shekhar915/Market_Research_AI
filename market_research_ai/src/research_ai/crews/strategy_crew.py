from crewai import Agent

from market_research_ai.src.research_ai.config import llm

from market_research_ai.src.research_ai.tools.tavily_search import TavilySearchTool

web_search_tool = TavilySearchTool()
llm = llm.get_llm()

strategy_crew = Agent(
    name="StrategyCrew",
    role = "Marketing Strategist",
    description="A crew that conducts business research and provides insights.",
    llm=llm,
    tools=[web_search_tool],
    goal = (
        "Design a go-to-market and marketing strategy for the business idea. "
        "Define positioning, channels, pricing approach and launch plan. "
        "Provide measurable KPIs with actionable insights. "
    ),
    backstory = (
        'You are a marketing strategist with expertise '
        'in turning research into practical launch plans. '
        'you challenge weak assumptions and produce final recommendations for the business report. '
    ),
    max_iter=5
)