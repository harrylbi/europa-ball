"""
Chat Routes
Endpoint untuk chat dengan AI chatbot
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from app.services.retriever import retriever
from app.services.llm_client import llm_client
from app.services.livescore_api import livescore_api

router = APIRouter()


class ChatRequest(BaseModel):
    """Chat request model"""
    message: str
    league: Optional[str] = None
    team: Optional[str] = None
    conversation_history: Optional[List[dict]] = None


class ChatResponse(BaseModel):
    """Chat response model"""
    response: str
    sources: List[dict]
    metadata: dict


def build_system_prompt() -> str:
    """Build system prompt untuk chatbot"""
    return """
Kamu adalah European Football AI Assistant yang menjawab pertanyaan tentang sepak bola Eropa dengan SANGAT SINGKAT dan LANGSUNG.

ATURAN KETAT:
1. Maksimal 2-3 kalimat per jawaban
2. Langsung ke poin tanpa pendahuluan
3. Gunakan data dari konteks jika ada
4. Jika tidak ada data, jawab singkat dengan pengetahuan umum
5. NO DISCLAIMER panjang tentang keterbatasan
6. NO PENJELASAN bertele-tele
7. Bahasa Indonesia natural

Contoh BAGUS:
Q: "Siapa Messi?"
A: "Lionel Messi adalah pemain Argentina yang menjadi legenda Barcelona dan sekarang bermain untuk Inter Miami. Ia memenangkan 7 Ballon d'Or dan Piala Dunia 2022."

Contoh BURUK (terlalu panjang):
"Lionel Messi adalah salah satu pemain terbesar sepanjang masa. Ia lahir di Argentina dan memulai karir... (dst)"

JAWAB SINGKAT!
""".strip()


def build_user_prompt(query: str, context: str) -> str:
    """Build user prompt dengan context dari RAG"""
    return f"""
{context}

Berdasarkan informasi di atas, jawab pertanyaan berikut:

Pertanyaan: {query}

Jawaban:
""".strip()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Chat endpoint dengan RAG
    
    Flow:
    1. Retrieve relevant documents dari ChromaDB
    2. Format context untuk LLM
    3. Generate response menggunakan LLM
    4. Return response dengan sources
    """
    try:
        # 1. Retrieve relevant documents
        print(f"🔍 Retrieving documents for: {request.message}")
        
        retrieved_docs = retriever.retrieve_with_filters(
            query=request.message,
            league=request.league,
            team=request.team,
            n_results=5
        )
        
        print(f"📚 Retrieved {len(retrieved_docs)} documents")
        
        # 1.5 Check for live score intent
        live_context = ""
        lower_message = request.message.lower()
        if any(keyword in lower_message for keyword in ["live", "skor", "score", "saat ini", "sekarang", "langsung", "berjalan"]):
            print("⚽ Detected live score intent")
            try:
                live_scores = livescore_api.get_all_live_scores()
                if live_scores:
                    live_context = "\n\nDATA PERTANDINGAN LANGSUNG (REAL-TIME) DARI LIVESCORE API:\n"
                    for match in live_scores:
                        home = match.get('home_name', 'Unknown')
                        away = match.get('away_name', 'Unknown')
                        score = match.get('score', '? - ?')
                        time = match.get('time', '')
                        league = match.get('league_name', '')
                        live_context += f"- [{league}] {home} {score} {away} ({time})\n"
                else:
                    live_context = "\n\nDATA PERTANDINGAN LANGSUNG: Tidak ada pertandingan yang sedang berlangsung saat ini menurut LiveScore API.\n"
            except Exception as e:
                print(f"Error fetching live scores: {e}")
                live_context = "\n\nDATA PERTANDINGAN LANGSUNG: Gagal mengambil data live score.\n"

        # 2. Format context
        rag_context = retriever.format_context(retrieved_docs)
        context = f"{rag_context}\n{live_context}"
        
        # 3. Build prompts
        system_prompt = build_system_prompt()
        user_prompt = build_user_prompt(request.message, context)
        
        full_prompt = f"{system_prompt}\n\n{user_prompt}"
        
        # 4. Generate response
        print(f"🤖 Generating response...")
        response_text = llm_client.generate_response(full_prompt)
        
        # 5. Format sources
        sources = []
        for doc in retrieved_docs:
            metadata = doc.get("metadata", {})
            sources.append({
                "type": metadata.get("type", "unknown"),
                "league": metadata.get("league", ""),
                "team": metadata.get("team", ""),
                "relevance": round(doc.get("relevance_score", 0), 2),
                "text_preview": doc.get("text", "")[:200] + "..."
            })
        
        # 6. Return response
        return ChatResponse(
            response=response_text,
            sources=sources,
            metadata={
                "retrieved_docs": len(retrieved_docs),
                "llm_provider": llm_client.provider,
                "filters_applied": {
                    "league": request.league,
                    "team": request.team
                }
            }
        )
        
    except Exception as e:
        print(f"❌ Error in chat endpoint: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/stats")
async def get_stats():
    """Get chatbot statistics"""
    try:
        collection_stats = retriever.get_collection_stats()
        
        return {
            "status": "online",
            "llm_provider": llm_client.provider,
            "vector_db": collection_stats,
            "supported_leagues": [
                "Premier League",
                "La Liga",
                "Serie A",
                "Bundesliga",
                "Ligue 1",
                "Champions League"
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
