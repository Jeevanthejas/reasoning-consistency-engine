"""Configuration management for the reasoning engine."""

from pydantic_settings import BaseSettings
import os

class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # LLM API Keys
    GEMINI_API_KEY: str = ""
    GROQ_API_KEY: str = ""
    OPENROUTER_API_KEY: str = ""
    HF_TOKEN: str = ""
    
    # Redis Configuration
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    
    # Application Configuration
    DEBUG: bool = False
    LOG_LEVEL: str = "INFO"
    ENVIRONMENT: str = "development"
    MAX_WORKERS: int = 4
    TIMEOUT_SECONDS: int = 30
    
    # Ensemble Configuration
    NUM_PARALLEL_ATTEMPTS: int = 8
    TEMPERATURE_MIN: float = 0.5
    TEMPERATURE_MAX: float = 1.2
    
    class Config:
        env_file = ".env"
        case_sensitive = True
        extra = "allow"

settings = Settings()

def validate_config():
    """Validate critical configuration values."""
    required_keys = {
        'GEMINI_API_KEY': 'Google Gemini API key',
        'GROQ_API_KEY': 'Groq API key',
        'OPENROUTER_API_KEY': 'OpenRouter API key'
    }
    
    missing = []
    for key, description in required_keys.items():
        if not getattr(settings, key, None):
            missing.append(f"{key} ({description})")
    
    if missing:
        print("⚠️  Warning: Missing API keys:")
        for key in missing:
            print(f"  - {key}")
        print()

validate_config()
