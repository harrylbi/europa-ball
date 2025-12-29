# ⚽ European Football AI Chatbot

<div align="center">

![Football AI](https://img.shields.io/badge/Football-AI-blue?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld0JveD0iMCAwIDI0IDI0Ij48cGF0aCBmaWxsPSJ3aGl0ZSIgZD0iTTEyIDJDNi40OCAyIDIgNi40OCAyIDEyczQuNDggMTAgMTAgMTAgMTAtNC40OCAxMC0xMFMxNy41MiAyIDEyIDJ6bTAgMThjLTQuNDEgMC04LTMuNTktOC04czMuNTktOCA4LTggOCAzLjU5IDggOC0zLjU5IDgtOCA4eiIvPjwvc3ZnPg==)
![Python](https://img.shields.io/badge/Python-3.9+-green?style=for-the-badge&logo=python)
![React](https://img.shields.io/badge/React-18-blue?style=for-the-badge&logo=react)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109-teal?style=for-the-badge&logo=fastapi)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_DB-purple?style=for-the-badge)

**AI Chatbot cerdas untuk menjawab semua pertanyaan tentang sepak bola Eropa menggunakan RAG (Retrieval Augmented Generation)**

[Features](#-features) • [Architecture](#-architecture) • [Quick Start](#-quick-start) • [Documentation](#-documentation)

</div>

---

## 🎯 Features

### ⚡ Core Capabilities
- 🤖 **AI-Powered Chat** - Menggunakan Google Gemini atau OpenAI
- 📊 **Real-time Data** - Data langsung dari API-Football
- 🧠 **RAG Architecture** - Retrieval Augmented Generation untuk akurasi tinggi
- 🔍 **Smart Search** - Vector similarity search dengan ChromaDB
- 🎨 **Modern UI** - React interface yang responsif dan menarik

### 📈 Football Knowledge
- **Statistik Klub** - Klasemen, performa, clean sheets
- **Statistik Pemain** - Top scorers, assists, ratings
- **Jadwal & Hasil** - Fixtures, live scores, head-to-head
- **Taktik & Formasi** - Analisis taktik tim
- **Sejarah** - Data historis pertandingan

### 🏆 Supported Leagues
- 🏴󠁧󠁢󠁥󠁮󠁧󠁿 **Premier League** (England)
- 🇪🇸 **La Liga** (Spain)
- 🇮🇹 **Serie A** (Italy)
- 🇩🇪 **Bundesliga** (Germany)
- 🇫🇷 **Ligue 1** (France)
- 🏆 **UEFA Champions League**

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         USER                                 │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                   FRONTEND (React + Vite)                    │
│  • Chat Interface                                            │
│  • League Filters                                            │
│  • Source Citations                                          │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP/REST
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                   BACKEND (FastAPI)                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Chat API   │  │ Football API │  │  Health API  │      │
│  └──────┬───────┘  └──────────────┘  └──────────────┘      │
│         │                                                    │
│         ▼                                                    │
│  ┌──────────────────────────────────────────────┐          │
│  │           RAG PIPELINE                        │          │
│  │  1. Query Embedding                           │          │
│  │  2. Vector Search (ChromaDB)                  │          │
│  │  3. Context Building                          │          │
│  │  4. LLM Generation (Gemini/OpenAI)            │          │
│  └──────────────────────────────────────────────┘          │
└────────────────────────┬────────────────────────────────────┘
                         │
         ┌───────────────┼───────────────┐
         ▼               ▼               ▼
┌────────────────┐ ┌──────────┐ ┌──────────────┐
│   ChromaDB     │ │  Gemini  │ │ API-Football │
│ Vector Database│ │    AI    │ │  Live Data   │
└────────────────┘ └──────────┘ └──────────────┘
```

### Tech Stack

#### Backend
- **Framework**: FastAPI
- **Language**: Python 3.9+
- **LLM**: Google Gemini API / OpenAI
- **Vector DB**: ChromaDB
- **Embeddings**: Gemini Embedding-001 / OpenAI text-embedding-3-small
- **Data Source**: API-Football

#### Frontend
- **Framework**: React 18
- **Build Tool**: Vite
- **Styling**: Vanilla CSS with modern design
- **HTTP Client**: Fetch API

#### Infrastructure
- **Containerization**: Docker & Docker Compose
- **Vector DB**: ChromaDB (Docker)

---

## 🚀 Quick Start

### Prerequisites
```bash
# Required
- Python 3.9+
- Node.js 18+
- Docker & Docker Compose

# API Keys
- API-Football key
- Google Gemini API key (or OpenAI)
```

### Installation

#### 1. Setup Environment
```bash
# Copy environment template
cp .env.example .env

# Edit with your API keys
nano .env
```

#### 2. Start ChromaDB
```bash
cd infra
docker-compose up -d
```

#### 3. Ingest Football Data
```bash
# Fetch data from API-Football
python ingest/fetch_football.py

# Normalize data
python ingest/normalize.py

# Create embeddings
python embeddings/create_embeddings.py
```

#### 4. Start Backend
```bash
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run server
python run.py
```

Backend will run on: **http://localhost:8080**

#### 5. Start Frontend
```bash
cd frontend/web

# Install dependencies
npm install

# Run dev server
npm run dev
```

Frontend will run on: **http://localhost:5173**

### 🎉 Done!
Open **http://localhost:5173** in your browser and start chatting!

---

## 📁 Project Structure

```
football-ai-chatbot/
├── infra/                      # Infrastructure
│   ├── docker-compose.yml      # ChromaDB container
│   └── chroma/                 # ChromaDB data
│
├── ingest/                     # Data ingestion pipeline
│   ├── fetch_football.py       # Fetch from API-Football
│   ├── normalize.py            # Normalize data
│   └── cron_job.sh            # Automated updates
│
├── embeddings/                 # Embedding pipeline
│   ├── create_embeddings.py    # Main pipeline
│   ├── embedder.py            # Embedding service
│   └── make_chunks.py         # Text chunking
│
├── backend/                    # FastAPI backend
│   ├── app/
│   │   ├── main.py            # FastAPI app
│   │   ├── config.py          # Configuration
│   │   ├── logger.py          # Logging setup
│   │   ├── utils.py           # Utilities
│   │   ├── routes/
│   │   │   └── chat.py        # Chat endpoints
│   │   └── services/
│   │       ├── football_api.py # Football API client
│   │       ├── retriever.py    # RAG retriever
│   │       └── llm_client.py   # LLM client
│   ├── requirements.txt
│   └── run.py                 # Server entry point
│
├── frontend/                   # React frontend
│   └── web/
│       ├── src/
│       │   ├── App.jsx
│       │   ├── components/
│       │   │   ├── Chat.jsx   # Main chat component
│       │   │   └── Chat.css   # Styling
│       │   └── services/
│       │       └── api.js     # API client
│       ├── index.html
│       └── package.json
│
├── docs/                       # Documentation
│   ├── prompt_templates.md     # Prompt engineering
│   └── runbook.md             # Operations guide
│
├── .env.example               # Environment template
└── README.md                  # This file
```

---

## 💡 Usage Examples

### Example Queries

```
"Siapa top scorer Premier League musim ini?"
"Bagaimana klasemen La Liga saat ini?"
"Statistik Manchester United musim ini"
"Hasil pertandingan terakhir Real Madrid vs Barcelona"
"Formasi yang digunakan Bayern Munich"
"Kapan pertandingan Liverpool selanjutnya?"
```

### API Usage

```bash
# Chat endpoint
curl -X POST http://localhost:8080/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Siapa top scorer Premier League?",
    "league": "Premier League"
  }'

# Health check
curl http://localhost:8080/health

# Get stats
curl http://localhost:8080/api/stats
```

---

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `FOOTBALL_API_KEY` | API-Football API key | Required |
| `LLM_PROVIDER` | LLM provider (gemini/openai) | `gemini` |
| `GEMINI_API_KEY` | Google Gemini API key | Required if using Gemini |
| `OPENAI_API_KEY` | OpenAI API key | Required if using OpenAI |
| `CHROMA_URL` | ChromaDB URL | `http://localhost:8000` |
| `RAG_TOP_K` | Number of documents to retrieve | `5` |
| `DEBUG` | Debug mode | `True` |

See `.env.example` for full list.

---

## 📚 Documentation

- **[Runbook](docs/runbook.md)** - Complete operational guide
- **[Prompt Templates](docs/prompt_templates.md)** - Prompt engineering guide
- **[API Docs](http://localhost:8080/docs)** - Interactive API documentation (when server is running)

---

## 🧪 Testing

### Test Backend
```bash
cd backend
python -m pytest tests/
```

### Test RAG Pipeline
```bash
python embeddings/create_embeddings.py
# Check for successful embedding creation
```

### Test Frontend
```bash
cd frontend/web
npm run test
```

---

## 🔄 Data Updates

### Manual Update
```bash
bash ingest/cron_job.sh
```

### Automated Updates (Cron)
```bash
# Add to crontab (daily at 3 AM)
0 3 * * * cd /path/to/projek-AI && bash ingest/cron_job.sh
```

---

## 🐛 Troubleshooting

### ChromaDB Not Connected
```bash
cd infra
docker-compose restart chromadb
```

### No Embeddings Found
```bash
python embeddings/create_embeddings.py
```

### API Rate Limit
- Check API-Football plan limits
- Reduce fetch frequency
- Wait for rate limit reset

See **[Runbook](docs/runbook.md)** for detailed troubleshooting.

---

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

## 📝 License

This project is for educational purposes.

---

## 🙏 Acknowledgments

- **API-Football** - Football data provider
- **Google Gemini** - AI model
- **ChromaDB** - Vector database
- **FastAPI** - Backend framework
- **React** - Frontend framework

---

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

<div align="center">

**Made with ⚽ and 🤖**

[⬆ Back to Top](#-european-football-ai-chatbot)

</div>
