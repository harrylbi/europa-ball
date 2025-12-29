"""
Configuration Module
Centralized configuration untuk backend
"""
import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Application settings"""
    
    # API Keys
    FOOTBALL_API_KEY: str = os.getenv("FOOTBALL_API_KEY", "")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    LIVESCORE_API_KEY: str = os.getenv("LIVESCORE_API_KEY", "")
    LIVESCORE_SECRET: str = os.getenv("LIVESCORE_SECRET", "")
    
    # LLM Configuration
    LLM_PROVIDER: str = os.getenv("LLM_PROVIDER", "gemini").lower()
    
    # ChromaDB Configuration
    CHROMA_URL: str = os.getenv("CHROMA_URL", "http://localhost:8000")
    CHROMA_API_KEY: str = os.getenv("CHROMA_API_KEY", "")
    CHROMA_COLLECTION: str = "football_knowledge"
    
    # Football API
    FOOTBALL_API_BASE_URL: str = "https://v3.football.api-sports.io"
    LIVESCORE_API_BASE_URL: str = "https://livescore-api.com/api-client"
    
    # RAG Configuration
    RAG_TOP_K: int = 5  # Number of documents to retrieve
    RAG_SIMILARITY_THRESHOLD: float = 0.7
    RAG_MAX_CONTEXT_LENGTH: int = 3000  # Max tokens for context
    
    # Server Configuration
    HOST: str = "0.0.0.0"
    PORT: int = int(os.getenv("PORT", 8080))
    DEBUG: bool = os.getenv("DEBUG", "True").lower() == "true"
    
    # CORS
    CORS_ORIGINS: list = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173",
    ]
    
    # Logging
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    
    # Cache Configuration
    ENABLE_CACHE: bool = True
    CACHE_TTL: int = 300  # 5 minutes
    
    @classmethod
    def validate(cls):
        """Validate required settings"""
        errors = []
        
        if not cls.FOOTBALL_API_KEY:
            errors.append("FOOTBALL_API_KEY is required")
        
        if cls.LLM_PROVIDER == "gemini" and not cls.GEMINI_API_KEY:
            errors.append("GEMINI_API_KEY is required when using Gemini")
        
        if cls.LLM_PROVIDER == "openai" and not cls.OPENAI_API_KEY:
            errors.append("OPENAI_API_KEY is required when using OpenAI")
        
        if cls.LLM_PROVIDER not in ["gemini", "openai"]:
            errors.append(f"Unsupported LLM provider: {cls.LLM_PROVIDER}")
        
        if errors:
            raise ValueError(f"Configuration errors: {', '.join(errors)}")
        
        return True


# Create settings instance
settings = Settings()