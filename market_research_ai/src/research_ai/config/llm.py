from crewai import LLM
from google.genai import types

from market_research_ai.src.research_ai.config.settings import settings

def get_llm():
    llm = LLM(
        model=settings.LLM_MODEL,
        api_key=settings.GEMINI_API_KEY,
        temperature=0.7, # creativity
        top_p=0.6, # diversity
        # Gemini often returns 503 under load: wait and retry instead of losing the whole run
        client_params={"http_options": types.HttpOptions(
            retry_options=types.HttpRetryOptions(attempts=6, initial_delay=5, max_delay=60)
        )}
    )

    return llm