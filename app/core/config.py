from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    app_name: str = "GenAI Eval Hub"
    version: str = "1.0.0"
    debug: bool = False
    database_url: str = "sqlite:///./genai_eval.db"
    api_v1_prefix: str = "/api/v1"
    
    class Config:
        env_file = ".env"


settings = Settings()

