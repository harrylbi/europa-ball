#!/bin/bash
# Setup Script untuk European Football AI Chatbot

set -e

echo "⚽ European Football AI Chatbot - Setup Script"
echo "=============================================="
echo ""

# Check prerequisites
echo "📋 Checking prerequisites..."

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.9+"
    exit 1
fi
echo "✅ Python 3 found: $(python3 --version)"

# Check Node.js
if ! command -v node &> /dev/null; then
    echo "❌ Node.js not found. Please install Node.js 18+"
    exit 1
fi
echo "✅ Node.js found: $(node --version)"

# Check Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Docker not found. Please install Docker"
    exit 1
fi
echo "✅ Docker found: $(docker --version)"

# Check Docker Compose
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose not found. Please install Docker Compose"
    exit 1
fi
echo "✅ Docker Compose found: $(docker-compose --version)"

echo ""
echo "📦 Setting up project..."

# Create .env if not exists
if [ ! -f .env ]; then
    echo "📝 Creating .env from template..."
    cp .env.example .env
    echo "⚠️  Please edit .env and add your API keys!"
    echo "   Required: FOOTBALL_API_KEY, GEMINI_API_KEY"
else
    echo "✅ .env already exists"
fi

# Setup backend
echo ""
echo "🐍 Setting up backend..."
cd backend

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

cd ..

# Setup frontend
echo ""
echo "⚛️  Setting up frontend..."
cd frontend/web

if [ ! -d "node_modules" ]; then
    echo "Installing Node.js dependencies..."
    npm install
else
    echo "✅ node_modules already exists"
fi

cd ../..

# Create data directories
echo ""
echo "📁 Creating data directories..."
mkdir -p data/raw
mkdir -p data/normalized
mkdir -p logs

# Start ChromaDB
echo ""
echo "🚀 Starting ChromaDB..."
cd infra
docker-compose up -d

echo "Waiting for ChromaDB to be ready..."
sleep 5

# Check ChromaDB health
if curl -s http://localhost:8000/api/v1/heartbeat > /dev/null; then
    echo "✅ ChromaDB is running"
else
    echo "⚠️  ChromaDB might not be ready yet. Please check with: docker-compose logs chromadb"
fi

cd ..

echo ""
echo "✅ Setup completed!"
echo ""
echo "📝 Next steps:"
echo "1. Edit .env and add your API keys"
echo "2. Run data ingestion: python ingest/fetch_football.py"
echo "3. Normalize data: python ingest/normalize.py"
echo "4. Create embeddings: python embeddings/create_embeddings.py"
echo "5. Start backend: cd backend && python run.py"
echo "6. Start frontend: cd frontend/web && npm run dev"
echo ""
echo "📚 See docs/runbook.md for detailed instructions"
