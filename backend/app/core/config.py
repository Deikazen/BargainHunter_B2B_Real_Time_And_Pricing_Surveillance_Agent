from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional


class Settings(BaseSettings):
    # API Keys
    AIML_API_KEY: str
    BRIGHTDATA_API_KEY: str
    PINECONE_API_KEY: str

    OPENAI_API_KEY: Optional[str] = None
    OPENROUTER_API_KEY: Optional[str] = None

    # DB Configuration
    DATABASE_URI: str

    # Project Settings
    PROJECT_NAME: str = "Surveillance Agent API"
    VERSION: str = "1.0.0"

    # Pinecone
    PINECONE_INDEX_NAME: str = "surveillance-index"
    PINECONE_DIMENSION: int = 1024

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
