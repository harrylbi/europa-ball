#!/usr/bin/env python3
"""
Run Backend Server
Entry point untuk menjalankan FastAPI backend
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    import uvicorn
    from app.config import settings
    from app.logger import logger
    
    logger.info("🚀 Starting European Football AI Chatbot Backend")
    logger.info(f"📍 Host: {settings.HOST}:{settings.PORT}")
    logger.info(f"🤖 LLM Provider: {settings.LLM_PROVIDER}")
    logger.info(f"📊 Debug Mode: {settings.DEBUG}")
    
    # Validate configuration
    try:
        settings.validate()
        logger.info("✅ Configuration validated")
    except ValueError as e:
        logger.error(f"❌ Configuration error: {e}")
        sys.exit(1)
    
    # Run server
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower()
    )
