from crewai import Agent

from market_research_ai.src.research_ai.config import llm

from market_research_ai.src.research_ai.tools.tavily_search import TavilySearchTool

web_search_tool = TavilySearchTool()
llm = llm.get_llm()

audit_crew = Agent(
    name="AuditCrew",
    role = "Business Research Quality Assurance",
    description="A crew that audits the content of a website and provides a summary of the findings.",
    llm=llm,
    tools=[web_search_tool],
    goal = (
        "Review the complete business report ",
        "list down all the assumptions made in the report and provide a summary of the findings."
        "List down the unexpected or unrealistic claims"
    ),
    backstory = (
        'You are a business research analyst with expertise '
        'in auditing business reports. ',
        'you challenge weak assumtions and produce final recommendations for the business report. ',
    ),
    max_iterations=3
)




