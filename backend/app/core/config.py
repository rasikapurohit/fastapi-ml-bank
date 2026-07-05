# settings for the project

from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal

class Settings(BaseSettings):
    # for environment
    ENVIRONMENT: Literal["development", "staging", "production"] = "development"

    model_config = SettingsConfigDict(
        env_file="../../../.envs/.env.local",
        env_ignore_empty=True,
        extra="ignore"
    )
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "FastAPI-ML-Banking"
    PROJECT_DESCRIPTION: str = "FastAPI-ML-Banking"
    SITE_NAME: str = "FastAPI-ML-Banking"

settings = Settings()