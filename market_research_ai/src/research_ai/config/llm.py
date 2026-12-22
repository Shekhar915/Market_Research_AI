from crewai import LLM

from market_research_ai.src.research_ai.config import settings

def get_llm():
    llm = LLM(
        model=settings.LLM_MODEL,
        api_key=settings.GEMINI_API_KEY,
        temperature=0.7, # creativity
        top_p=0.6 # diversity
    )

    return llm