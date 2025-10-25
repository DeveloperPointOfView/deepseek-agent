from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    # Deepseek API Configuration
    DEEPSEEK_API_KEY: str
    DEEPSEEK_MODEL: str = "deepseek-chat"  # Default model
    DEEPSEEK_API_BASE: str = "https://api.deepseek.com/v1"  # Adjust if needed

    # Server Configuration
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = False
    
    # Redis Configuration (for rate limiting and caching)
    REDIS_URL: str = "redis://redis:6379/0"
    
    # MongoDB Configuration (for chat history)
    MONGODB_URL: str = "mongodb://mongodb:27017"
    MONGODB_DB: str = "deepseek_agent"

    class Config:
        env_file = ".env"

@lru_cache()
def get_settings() -> Settings:
    return Settings()