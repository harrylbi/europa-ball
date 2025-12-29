# European Football AI Chatbot - Runbook

## 📋 Table of Contents
1. [Prerequisites](#prerequisites)
2. [Installation](#installation)
3. [Configuration](#configuration)
4. [Running the Application](#running-the-application)
5. [Data Pipeline](#data-pipeline)
6. [Troubleshooting](#troubleshooting)
7. [API Documentation](#api-documentation)

---

## Prerequisites

### Required Software
- Python 3.9+
- Node.js 18+
- Docker & Docker Compose
- Git

### API Keys Required
1. **API-Football**: Get from [api-football.com](https://www.api-football.com/)
2. **Google Gemini API**: Get from [Google AI Studio](https://makersuite.google.com/app/apikey)
3. **OpenAI API** (optional): Get from [OpenAI Platform](https://platform.openai.com/)

---

## Installation

### 1. Clone Repository
```bash
cd /path/to/your/workspace
# Repository sudah ada di: projek-AI
```

### 2. Setup Backend

```bash
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# atau
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### 3. Setup Frontend

```bash
cd frontend/web

# Install dependencies
npm install
```

### 4. Setup ChromaDB

```bash
cd infra

# Start ChromaDB with Docker
docker-compose up -d

# Verify ChromaDB is running
curl http://localhost:8000/api/v1/heartbeat
```

---

## Configuration

### 1. Environment Variables

Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

Edit `.env` dengan API keys Anda:
```env
FOOTBALL_API_KEY=your_actual_key
GEMINI_API_KEY=your_actual_key
OPENAI_API_KEY=your_actual_key  # optional
LLM_PROVIDER=gemini
CHROMA_URL=http://localhost:8000
```

### 2. Verify Configuration

```bash
cd backend
python -c "from app.config import settings; settings.validate(); print('✅ Config OK')"
```

---

## Running the Application

### Step 1: Start ChromaDB

```bash
cd infra
docker-compose up -d

# Check logs
docker-compose logs -f chromadb
```

### Step 2: Ingest Football Data

```bash
# Fetch data from API-Football
python ingest/fetch_football.py

# Normalize data
python ingest/normalize.py

# Create embeddings and store in ChromaDB
python embeddings/create_embeddings.py
```

**Expected Output:**
```
🚀 Starting Football Data Ingestion...
📅 Season: 2024
📊 Fetching Premier League...
  ✓ Standings fetched
  ✓ Fixtures fetched
  ✓ Top scorers fetched
...
✅ Data ingestion completed!
```

### Step 3: Start Backend

```bash
cd backend
python run.py
```

**Expected Output:**
```
🚀 Starting European Football AI Chatbot Backend
📍 Host: 0.0.0.0:8080
🤖 LLM Provider: gemini
✅ Configuration validated
✅ Gemini LLM initialized
✅ Connected to ChromaDB collection: football_knowledge
INFO:     Uvicorn running on http://0.0.0.0:8080
```

**Test Backend:**
```bash
# Health check
curl http://localhost:8080/health

# Test chat
curl -X POST http://localhost:8080/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Siapa top scorer Premier League?"}'
```

### Step 4: Start Frontend

```bash
cd frontend/web

# Development mode
npm run dev
```

**Expected Output:**
```
VITE v5.0.8  ready in 500 ms

➜  Local:   http://localhost:5173/
➜  Network: use --host to expose
```

### Step 5: Access Application

Open browser: **http://localhost:5173**

---

## Data Pipeline

### Manual Data Update

```bash
# Full pipeline
bash ingest/cron_job.sh
```

### Automated Updates (Cron)

Add to crontab:
```bash
crontab -e

# Add this line (update daily at 3 AM)
0 3 * * * cd /path/to/projek-AI && bash ingest/cron_job.sh >> logs/cron.log 2>&1
```

### Data Flow

```
API-Football
    ↓
fetch_football.py (Raw JSON)
    ↓
normalize.py (Normalized Chunks)
    ↓
create_embeddings.py (Vector Embeddings)
    ↓
ChromaDB (Vector Database)
    ↓
RAG Retriever
    ↓
LLM (Gemini/OpenAI)
    ↓
User Response
```

---

## Troubleshooting

### ChromaDB Connection Failed

**Error:**
```
❌ Failed to connect to ChromaDB: Connection refused
```

**Solution:**
```bash
cd infra
docker-compose down
docker-compose up -d
docker-compose ps  # Check status
```

### No Embeddings Found

**Error:**
```
⚠️ ChromaDB not connected, returning empty results
```

**Solution:**
```bash
# Re-run embedding pipeline
python embeddings/create_embeddings.py
```

### API Rate Limit

**Error:**
```
Error fetching standings for league 39: 429 Too Many Requests
```

**Solution:**
- Wait for rate limit reset
- Check API-Football plan limits
- Reduce fetch frequency

### LLM API Error

**Error:**
```
Error generating with Gemini: API key not valid
```

**Solution:**
```bash
# Verify API key
echo $GEMINI_API_KEY

# Update .env
nano .env

# Restart backend
```

### Frontend Can't Connect to Backend

**Error:**
```
Failed to fetch: Network request failed
```

**Solution:**
```bash
# Check backend is running
curl http://localhost:8080/health

# Check CORS settings in backend/app/config.py
# Verify frontend API URL in frontend/web/src/services/api.js
```

---

## API Documentation

### Endpoints

#### 1. Health Check
```
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "llm_provider": "gemini",
  "chromadb": {
    "total_documents": 150,
    "collection_name": "football_knowledge",
    "status": "connected"
  },
  "api_configured": true
}
```

#### 2. Chat
```
POST /api/chat
```

**Request:**
```json
{
  "message": "Siapa top scorer Premier League?",
  "league": "Premier League",
  "team": null
}
```

**Response:**
```json
{
  "response": "Berdasarkan data terkini...",
  "sources": [
    {
      "type": "player_stats",
      "league": "Premier League",
      "team": "Manchester City",
      "relevance": 0.95,
      "text_preview": "Pemain: Erling Haaland..."
    }
  ],
  "metadata": {
    "retrieved_docs": 5,
    "llm_provider": "gemini",
    "filters_applied": {
      "league": "Premier League",
      "team": null
    }
  }
}
```

#### 3. Stats
```
GET /api/stats
```

**Response:**
```json
{
  "status": "online",
  "llm_provider": "gemini",
  "vector_db": {
    "total_documents": 150,
    "collection_name": "football_knowledge",
    "status": "connected"
  },
  "supported_leagues": [
    "Premier League",
    "La Liga",
    "Serie A",
    "Bundesliga",
    "Ligue 1",
    "Champions League"
  ]
}
```

---

## Performance Optimization

### 1. Increase RAG Results
```python
# backend/app/config.py
RAG_TOP_K: int = 10  # Increase from 5
```

### 2. Adjust Context Length
```python
# backend/app/config.py
RAG_MAX_CONTEXT_LENGTH: int = 5000  # Increase from 3000
```

### 3. Enable Caching
```python
# backend/app/config.py
ENABLE_CACHE: bool = True
CACHE_TTL: int = 600  # 10 minutes
```

---

## Monitoring

### Check Logs

**Backend:**
```bash
cd backend
tail -f logs/app.log
```

**ChromaDB:**
```bash
cd infra
docker-compose logs -f chromadb
```

### Metrics to Monitor
- Response time
- ChromaDB query performance
- LLM API usage
- Error rates

---

## Backup & Recovery

### Backup ChromaDB Data
```bash
cd infra
docker-compose down
tar -czf chroma-backup-$(date +%Y%m%d).tar.gz chroma/
docker-compose up -d
```

### Restore ChromaDB Data
```bash
cd infra
docker-compose down
tar -xzf chroma-backup-YYYYMMDD.tar.gz
docker-compose up -d
```

---

## Support

For issues or questions:
1. Check this runbook
2. Review logs
3. Check API documentation
4. Verify configuration

---

**Last Updated:** 2024-12-09
**Version:** 1.0.0
