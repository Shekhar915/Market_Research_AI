from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    LLM_MODEL: str
    GEMINI_API_KEY: str
    TAVILY_API_KEY: str

    reports_dir: str = "reports"


    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


@lru_cache()
def get_settings():
    return Settings()

settings = get_settings()

