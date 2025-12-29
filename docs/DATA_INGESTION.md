# Data Ingestion Guide - European Football AI Chatbot

## 📊 Overview

Project ini support **2 mode** data:

1. **General Knowledge Mode** (Saat ini AKTIF) ✅
   - AI menggunakan knowledge bawaan tentang sepak bola
   - Memberikan informasi umum yang akurat
   - Tidak memerlukan database eksternal

2. **Real-time RAG Mode** (Butuh API keys valid)
   - Mengambil data live dari Football API
   - Menyimpan ke ChromaDB via embeddings
   - AI menjawab dengan data real-time

---

## 🎯 Cara Mendapatkan Data Real-time

###API Keys Yang Dibutuhkan:

#### 1. **Gemini API Key** (untuk embeddings)
```
Website: https://makersuite.google.com/app/apikey
Status: ✅ Ada (tapi quota limited)
Fungsi: Generate embeddings untuk ChromaDB
```

#### 2. **Football API Key** (untuk data sepak bola)
```
Website: https://www.api-football.com/
Status: ⚠️ Perlu didaftarkan
Fungsi: Fetch klasemen, statistik, hasil pertandingan
Plan: Free tier (100 requests/day)
```

---

## 🚀 Step-by-Step: Menambah Data Real-time

### Step 1: Dapatkan Football API Key

```bash
# 1. Register di https://www.api-football.com/
# 2. Copy API key dari dashboard
# 3. Update .env file:

FOOTBALL_API_KEY=your_api_football_key_here
```

### Step 2: Test API Connection

```bash
cd backend
source ../venv/bin/activate
python quick_ingest.py
```

### Step 3: Load Data ke ChromaDB

Jika API Football bekerja:
```bash
python quick_ingest.py  # Fetch & load real data
```

Jika ingin testing dulu dengan mock data:
```bash
python load_mock_data.py  # Load sample data
```

---

## 📋 Scripts Available

### 1. `quick_ingest.py`
- Fetch data real-time dari Football API
- Generate embeddings dengan Gemini
- Load langsung ke ChromaDB
- Use case: Production data

### 2. `load_mock_data.py`
- Load sample data (realistic but mock)
- Good for testing & demo
- Tidak perlu Football API
- Use case: Development/testing

### 3. Full Pipeline (advanced)
```bash
# Step 1: Fetch raw data
cd ../ingest
python fetch_football.py

# Step 2: Normalize data
python normalize.py

# Step 3: Create embeddings
cd ../embeddings
python create_embeddings.py
```

---

## ⚡ Quick Start (Without APIs)

Jika tidak punya API keys atau quota habis, AI tetap berfungsi dengan **general knowledge mode**:

```bash
# Frontend + Backend sudah berjalan
# AI akan jawab dengan knowledge umum

# Contoh pertanyaan yang tetap dijawab:
- "Siapa Lionel Messi?"
- "Jelaskan formasi 4-3-3"
- "Apa itu offside?"
- "Sejarah Liga Champions"
```

---

## 🔧 Troubleshooting

### Error: "Quota exceeded" (Gemini Embeddings)

**Solusi 1**: Tunggu 24 jam (quota reset)

**Solusi 2**: Gunakan multiple API keys (rotate)

**Solusi 3**: Upgrade ke paid plan

### Error: "No data from Football API"

**Cek:**
1. API key valid?
2. Quota masih ada? (100/day untuk free tier)

3. Internet connection?

**Test manual:**
```bash
curl -H "x-rapidapi-key: YOUR_KEY" \
     -H "x-rapidapi-host: v3.football.api-sports.io" \
     "https://v3.football.api-sports.io/standings?league=39&season=2024"
```

---

## 📊 Data Structure

### Metadata Fields:
```json
{
  "type": "standings|statistics|fixtures",
  "league": "Premier League|La Liga|etc",
  "season": "2024-2025",
  "fetched_at": "2024-12-09T14:00:00",
  "source": "api-football|sample_data"
}
```

### Text Format (Example):
```
Klasemen Premier League Musim 2024/2025:

1. Liverpool
   Main: 15, Menang: 11, Seri: 3, Kalah: 1
   Gol: 32-12, Poin: 36
...
```

---

## 🎓 Best Practices

### Data Freshness:
- Update data **daily** untuk real-time experience
- Schedule cron job untuk auto-update
- Monitor API quota usage

### Embedding Strategy:
- Chunk long texts (max 500 chars)
- Use overlap untuk context
- Store metadata untuk filtering

### Query Optimization:
- Filter by league/team saat query
- Set relevance threshold (>0.7)
- Limit results (top 5)

---

## 📝 Future Enhancements

1. **Auto-refresh**: Cron job untuk daily updates
2. **More data types**: Player stats, transfers, news
3. **Historical data**: Multi-season comparisons
4. **Live scores**: Real-time match updates
5. **Caching**: Redis untuk frequent queries

---

## 🆘 Support

### Gemini API Issues:
- Docs: https://ai.google.dev/gemini-api/docs
- Limits: https://ai.google.dev/gemini-api/docs/rate-limits

### Football API Issues:
- Docs: https://www.api-football.com/documentation-v3
- Support: support@api-football.com

---

## ✅ Current Status

| Component | Status | Notes |
|-----------|--------|-------|
| Frontend | ✅ Working | Premium UI, fully responsive |
| Backend API | ✅ Working | FastAPI + Gemini chat |
| General Knowledge | ✅ Active | AI answers without database |
| ChromaDB | ✅ Connected | Ready for data |
| Gemini Embeddings | ⚠️ Quota | Need fresh API key or wait |
| Football API | ⚠️ Setup | Need API key |
| RAG Mode | 🔜 Pending | Needs data ingestion |

---

**Bottom Line**: Chatbot **sudah berfungsi** dengan general knowledge. Untuk data real-time, butuh API keys yang valid tanpa quota limits.
