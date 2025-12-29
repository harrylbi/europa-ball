# Quick Reference - European Football AI Chatbot

## 🚀 Quick Start (First Time)

```bash
# 1. Setup everything
chmod +x setup.sh && ./setup.sh

# 2. Edit .env with your API keys
nano .env

# 3. Start ChromaDB
cd infra && docker-compose up -d && cd ..

# 4. Run data pipeline
python ingest/fetch_football.py
python ingest/normalize.py
python embeddings/create_embeddings.py

# 5. Start backend (Terminal 1)
cd backend && source venv/bin/activate && python run.py

# 6. Start frontend (Terminal 2)
cd frontend/web && npm run dev
```

---

## 🔄 Daily Usage

### Start Everything
```bash
# Terminal 1: ChromaDB (if not running)
cd infra && docker-compose up -d

# Terminal 2: Backend
cd backend && source venv/bin/activate && python run.py

# Terminal 3: Frontend
cd frontend/web && npm run dev
```

### Stop Everything
```bash
# Stop frontend: Ctrl+C in terminal
# Stop backend: Ctrl+C in terminal

# Stop ChromaDB
cd infra && docker-compose down
```

---

## 📊 Data Management

### Update Football Data
```bash
# Manual update
python ingest/fetch_football.py
python ingest/normalize.py
python embeddings/create_embeddings.py

# Or use automated script
bash ingest/cron_job.sh
```

### Check Data Status
```bash
# Check raw data
ls -lh data/raw/

# Check normalized data
ls -lh data/normalized/

# Check ChromaDB
curl http://localhost:8000/api/v1/heartbeat
```

---

## 🧪 Testing

### Test Backend
```bash
cd backend
python test_backend.py
```

### Test API Endpoints
```bash
# Health check
curl http://localhost:8080/health

# Stats
curl http://localhost:8080/api/stats

# Chat
curl -X POST http://localhost:8080/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Siapa top scorer Premier League?"}'
```

---

## 🔧 Troubleshooting

### ChromaDB Issues
```bash
# Restart ChromaDB
cd infra
docker-compose restart chromadb

# Check logs
docker-compose logs -f chromadb

# Full reset
docker-compose down
docker-compose up -d
```

### Backend Issues
```bash
# Check configuration
cd backend
python -c "from app.config import settings; settings.validate()"

# Check logs
tail -f logs/app.log

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Frontend Issues
```bash
cd frontend/web

# Clear cache
rm -rf node_modules package-lock.json
npm install

# Check build
npm run build
```

---

## 📁 Important Files

### Configuration
- `.env` - Environment variables (API keys)
- `backend/app/config.py` - Backend configuration
- `frontend/web/.env.example` - Frontend env template

### Data
- `data/raw/` - Raw API responses
- `data/normalized/` - Processed chunks
- `infra/chroma/` - ChromaDB data

### Logs
- `logs/` - Application logs
- `docker-compose logs` - Container logs

---

## 🔑 Environment Variables

### Required
```env
FOOTBALL_API_KEY=your_api_key_here
GEMINI_API_KEY=your_gemini_key_here
```

### Optional
```env
LLM_PROVIDER=gemini  # or openai
CHROMA_URL=http://localhost:8000
RAG_TOP_K=5
DEBUG=True
LOG_LEVEL=INFO
```

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Root endpoint |
| GET | `/health` | Health check |
| GET | `/api/stats` | Chatbot statistics |
| POST | `/api/chat` | Chat with AI |
| GET | `/docs` | API documentation |

---

## 🎯 Example Queries

```
"Siapa top scorer Premier League musim ini?"
"Bagaimana klasemen La Liga saat ini?"
"Statistik Manchester United musim ini"
"Hasil pertandingan terakhir Real Madrid vs Barcelona"
"Formasi yang digunakan Bayern Munich"
"Kapan pertandingan Liverpool selanjutnya?"
"Head to head Arsenal vs Chelsea"
"Pemain dengan assist terbanyak di Serie A"
```

---

## 🐳 Docker Commands

```bash
# Start ChromaDB
docker-compose up -d

# Stop ChromaDB
docker-compose down

# View logs
docker-compose logs -f chromadb

# Restart
docker-compose restart chromadb

# Check status
docker-compose ps
```

---

## 📦 Package Management

### Backend (Python)
```bash
cd backend

# Install
pip install -r requirements.txt

# Update
pip install --upgrade -r requirements.txt

# Add new package
pip install package_name
pip freeze > requirements.txt
```

### Frontend (Node)
```bash
cd frontend/web

# Install
npm install

# Update
npm update

# Add new package
npm install package_name
```

---

## 🔍 Debugging

### Check Services Status
```bash
# ChromaDB
curl http://localhost:8000/api/v1/heartbeat

# Backend
curl http://localhost:8080/health

# Frontend
curl http://localhost:5173
```

### View Logs
```bash
# Backend logs
cd backend && tail -f logs/app.log

# ChromaDB logs
cd infra && docker-compose logs -f chromadb

# Frontend logs (in terminal running npm run dev)
```

---

## 🎨 Frontend URLs

- **Development**: http://localhost:5173
- **Backend API**: http://localhost:8080
- **API Docs**: http://localhost:8080/docs
- **ChromaDB**: http://localhost:8000

---

## 💾 Backup & Restore

### Backup ChromaDB
```bash
cd infra
docker-compose down
tar -czf chroma-backup-$(date +%Y%m%d).tar.gz chroma/
docker-compose up -d
```

### Restore ChromaDB
```bash
cd infra
docker-compose down
tar -xzf chroma-backup-YYYYMMDD.tar.gz
docker-compose up -d
```

---

## 📚 Documentation

- `README.md` - Main documentation
- `docs/runbook.md` - Operational guide
- `docs/prompt_templates.md` - Prompt engineering
- `PROJECT_SUMMARY.md` - Architecture overview
- This file - Quick reference

---

## 🆘 Common Errors

### "ChromaDB not connected"
```bash
cd infra && docker-compose up -d
```

### "No embeddings found"
```bash
python embeddings/create_embeddings.py
```

### "API key not valid"
```bash
# Check .env file
cat .env | grep API_KEY

# Update if needed
nano .env
```

### "Module not found"
```bash
# Backend
cd backend && pip install -r requirements.txt

# Frontend
cd frontend/web && npm install
```

---

## 🎓 Learning Path

1. ✅ Setup project
2. ✅ Understand RAG architecture
3. ✅ Run data pipeline
4. ✅ Test backend services
5. ✅ Explore frontend
6. ✅ Customize prompts
7. ✅ Add new features

---

## 📞 Support

For detailed help:
1. Check `docs/runbook.md`
2. Review error logs
3. Test individual components
4. Verify configuration

---

**Quick Tip**: Bookmark this file for fast reference! 🔖
