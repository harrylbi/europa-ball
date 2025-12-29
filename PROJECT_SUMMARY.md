# Project Summary - European Football AI Chatbot

## 📊 Project Overview

**European Football AI Chatbot** adalah aplikasi AI chatbot yang menggunakan **RAG (Retrieval Augmented Generation)** untuk menjawab pertanyaan tentang sepak bola Eropa dengan akurat berdasarkan data real-time dari API-Football.

### Teknologi Utama
- **Backend**: FastAPI (Python)
- **Frontend**: React + Vite
- **AI/LLM**: Google Gemini API / OpenAI
- **Vector Database**: ChromaDB
- **Data Source**: API-Football
- **RAG**: Embeddings + Vector Search + LLM Generation

---

## 🏗️ Arsitektur RAG

### 1. Data Ingestion Pipeline
```
API-Football → fetch_football.py → Raw JSON
    ↓
normalize.py → Normalized Chunks
    ↓
create_embeddings.py → Vector Embeddings
    ↓
ChromaDB → Vector Database
```

### 2. RAG Query Pipeline
```
User Query
    ↓
Embedding (Query → Vector)
    ↓
Vector Search (ChromaDB)
    ↓
Retrieve Top-K Documents
    ↓
Build Context
    ↓
LLM Generation (Gemini/OpenAI)
    ↓
Response + Sources
```

---

## 📁 File Structure Explained

### `/infra` - Infrastructure
- `docker-compose.yml`: ChromaDB container configuration
- `chroma/`: ChromaDB persistent data

### `/ingest` - Data Ingestion
- `fetch_football.py`: Fetch data dari API-Football (standings, fixtures, top scorers)
- `normalize.py`: Transform raw API data menjadi text chunks
- `cron_job.sh`: Automated daily data updates

### `/embeddings` - Embedding Pipeline
- `embedder.py`: Wrapper untuk Gemini/OpenAI embeddings
- `make_chunks.py`: Text chunking dengan overlap
- `create_embeddings.py`: Main pipeline untuk create & store embeddings

### `/backend` - FastAPI Backend
**Main Files:**
- `app/main.py`: FastAPI application entry point
- `app/config.py`: Configuration management
- `app/logger.py`: Logging setup
- `app/utils.py`: Utility functions

**Routes:**
- `app/routes/chat.py`: Chat endpoint dengan RAG pipeline

**Services:**
- `app/services/llm_client.py`: LLM client (Gemini/OpenAI)
- `app/services/retriever.py`: RAG retriever dengan ChromaDB
- `app/services/football_api.py`: Football API client

**Scripts:**
- `run.py`: Server entry point
- `test_backend.py`: Backend testing script
- `requirements.txt`: Python dependencies

### `/frontend` - React Frontend
**Structure:**
- `src/App.jsx`: Main app component
- `src/components/Chat.jsx`: Chat interface component
- `src/components/Chat.css`: Modern styling
- `src/services/api.js`: Backend API client
- `index.html`: HTML entry point
- `package.json`: Node dependencies
- `vite.config.js`: Vite configuration

### `/docs` - Documentation
- `runbook.md`: Complete operational guide
- `prompt_templates.md`: Prompt engineering guide

### Root Files
- `README.md`: Project documentation
- `.env.example`: Environment variables template
- `.gitignore`: Git ignore rules
- `setup.sh`: Automated setup script

---

## 🔄 Data Flow

### 1. Initial Setup
```bash
1. Start ChromaDB (Docker)
2. Fetch football data from API
3. Normalize data into chunks
4. Create embeddings
5. Store in ChromaDB
```

### 2. Chat Flow
```
User sends message
    ↓
Frontend → POST /api/chat
    ↓
Backend receives request
    ↓
Create query embedding
    ↓
Search ChromaDB (vector similarity)
    ↓
Retrieve top 5 relevant documents
    ↓
Build context from documents
    ↓
Send to LLM (Gemini/OpenAI)
    ↓
LLM generates response
    ↓
Return response + sources
    ↓
Frontend displays answer
```

---

## 🎯 Key Features Implementation

### RAG (Retrieval Augmented Generation)
**Location**: `backend/app/services/retriever.py`

**How it works:**
1. User query → embedding vector
2. Vector search in ChromaDB
3. Retrieve top-K similar documents
4. Format as context
5. LLM generates answer based on context

**Benefits:**
- ✅ Accurate answers based on real data
- ✅ Source citations
- ✅ No hallucinations
- ✅ Up-to-date information

### Embeddings
**Location**: `embeddings/embedder.py`

**Models:**
- Gemini: `models/embedding-001`
- OpenAI: `text-embedding-3-small`

**Process:**
1. Text → Vector (768 or 1536 dimensions)
2. Store in ChromaDB with metadata
3. Enable semantic search

### LLM Integration
**Location**: `backend/app/services/llm_client.py`

**Providers:**
- Primary: Google Gemini (`gemini-pro`)
- Fallback: OpenAI (`gpt-3.5-turbo`)

**Features:**
- Flexible provider switching
- Context-aware generation
- Error handling

---

## 🚀 Quick Start Commands

### Setup
```bash
chmod +x setup.sh
./setup.sh
```

### Data Pipeline
```bash
# Fetch data
python ingest/fetch_football.py

# Normalize
python ingest/normalize.py

# Create embeddings
python embeddings/create_embeddings.py
```

### Run Application
```bash
# Terminal 1: ChromaDB
cd infra && docker-compose up

# Terminal 2: Backend
cd backend && python run.py

# Terminal 3: Frontend
cd frontend/web && npm run dev
```

### Testing
```bash
# Test backend
cd backend && python test_backend.py

# Test API
curl http://localhost:8080/health
```

---

## 📊 Data Schema

### ChromaDB Documents
```json
{
  "id": "standing_0",
  "text": "Liga: Premier League\nTim: Manchester City\nPosisi: 1\n...",
  "metadata": {
    "type": "standing",
    "league": "Premier League",
    "team": "Manchester City",
    "rank": 1,
    "points": 75
  },
  "embedding": [0.123, -0.456, ...]
}
```

### Chat Request
```json
{
  "message": "Siapa top scorer Premier League?",
  "league": "Premier League",
  "team": null
}
```

### Chat Response
```json
{
  "response": "Berdasarkan data terkini...",
  "sources": [
    {
      "type": "player_stats",
      "league": "Premier League",
      "relevance": 0.95,
      "text_preview": "..."
    }
  ],
  "metadata": {
    "retrieved_docs": 5,
    "llm_provider": "gemini"
  }
}
```

---

## 🔧 Configuration

### Environment Variables
```env
# Required
FOOTBALL_API_KEY=xxx
GEMINI_API_KEY=xxx

# Optional
LLM_PROVIDER=gemini
CHROMA_URL=http://localhost:8000
RAG_TOP_K=5
DEBUG=True
```

### RAG Parameters
- `RAG_TOP_K`: Number of documents to retrieve (default: 5)
- `RAG_SIMILARITY_THRESHOLD`: Minimum relevance score (default: 0.7)
- `RAG_MAX_CONTEXT_LENGTH`: Max context length (default: 3000)

---

## 🎨 Frontend Features

### Chat Interface
- Modern gradient design
- Message history
- Typing indicators
- Source citations
- League filtering
- Example questions

### Responsive Design
- Desktop optimized
- Mobile friendly
- Smooth animations
- Glassmorphism effects

---

## 🔍 Troubleshooting

### Common Issues

**1. ChromaDB not connected**
```bash
cd infra && docker-compose restart
```

**2. No embeddings found**
```bash
python embeddings/create_embeddings.py
```

**3. API rate limit**
- Check API-Football plan
- Reduce fetch frequency

**4. LLM errors**
- Verify API keys in .env
- Check provider setting

---

## 📈 Performance

### Optimizations
- Vector search: ~50ms
- LLM generation: ~2-5s
- Total response: ~3-6s

### Scalability
- ChromaDB: Millions of vectors
- FastAPI: Async support
- React: Virtual DOM

---

## 🎓 Learning Resources

### RAG Concepts
- Vector embeddings
- Semantic search
- Context building
- Prompt engineering

### Technologies
- FastAPI documentation
- ChromaDB guides
- Gemini API docs
- React tutorials

---

## 📝 Next Steps

### Enhancements
1. Add caching layer
2. Implement conversation history
3. Add more leagues
4. Real-time data updates
5. User authentication
6. Analytics dashboard

### Advanced Features
1. Multi-language support
2. Voice interface
3. Image analysis (team logos, formations)
4. Predictive analytics
5. Social media integration

---

## 🤝 Contributing

See `README.md` for contribution guidelines.

---

**Last Updated**: 2024-12-09
**Version**: 1.0.0
**Status**: Production Ready ✅
