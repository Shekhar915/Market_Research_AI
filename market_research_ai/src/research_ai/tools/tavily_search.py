from tavily import TavilyClient 
import json

from pydantic import BaseModel, Field
from crewai.tools import BaseTool

from market_research_ai.src.research_ai.config.settings import settings

# we are defining a tool that uses the Tavily API to search for information on the web. The tool takes a query as input and returns the search results.
class TavilySearchInput(BaseModel):
    query: str = Field(description="The search query for the Tavily API to find " \
    "the information on the web.")

# create a custom crew tool
class TavilySearchTool(BaseTool):
    name: str = "WebsiteSearchTool"
    description: str = "A tool that uses the Tavily API to search for information on the web."
    args_schema: type[BaseModel] = TavilySearchInput

    def _run(self, query: str) -> str:
        # create a Tavily client using the API key from the settings
        tavily_client = TavilyClient(api_key=settings.TAVILY_API_KEY)
        # use the Tavily client to search for the query and return the results
        response = tavily_client.search(query = query, max_results=3, topic = "general")
        

        result = []

        for item in response.get('results', []):
            result.append(item.get('title', 'No title available') + " - " + item.get('url', 'No URL available') + " - " + item.get('content', 'No content available'))

        return json.dumps(result, indent=4)