"""
FastAPI Main Application
European Football AI Chatbot Backend
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routes import chat

# Validate configuration
settings.validate()

# Create FastAPI app
app = FastAPI(
    title="European Football AI Chatbot",
    description="AI Chatbot untuk menjawab pertanyaan tentang sepak bola Eropa menggunakan RAG",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(chat.router, prefix="/api", tags=["chat"])


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "European Football AI Chatbot API",
        "version": "1.0.0",
        "status": "online",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    from app.services.retriever import retriever
    
    collection_stats = retriever.get_collection_stats()
    
    return {
        "status": "healthy",
        "llm_provider": settings.LLM_PROVIDER,
        "chromadb": collection_stats,
        "api_configured": bool(settings.FOOTBALL_API_KEY)
    }


if __name__ == "__main__":
    import uvicorn
    
    print(f"""
    ⚽ European Football AI Chatbot
    🚀 Starting server...
    📍 URL: http://{settings.HOST}:{settings.PORT}
    📚 Docs: http://{settings.HOST}:{settings.PORT}/docs
    🤖 LLM: {settings.LLM_PROVIDER}
    """)
    
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )
