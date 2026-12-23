from functools import lru_cache
from pathlib import Path
from typing import ClassVar

from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_DIR = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    LLM_MODEL: str
    GEMINI_API_KEY: str
    TAVILY_API_KEY: str

    reports_dir: str = "reports"
    PROJECT_DIR: ClassVar[Path] = PROJECT_DIR


    model_config = SettingsConfigDict(env_file=PROJECT_DIR / ".env", env_file_encoding="utf-8",
                                      extra="ignore", str_strip_whitespace=True)


@lru_cache()
def get_settings():
    return Settings()

settings = get_settings()

