#!/bin/bash
# Cron job untuk update data football secara berkala
# Jalankan setiap hari jam 3 pagi: 0 3 * * * /path/to/cron_job.sh

set -e

echo "🚀 Starting Football Data Update - $(date)"

# Navigate to project directory
cd "$(dirname "$0")/.."

# Activate virtual environment if exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Fetch latest data
echo "📥 Fetching latest football data..."
python ingest/fetch_football.py

# Normalize data
echo "🔄 Normalizing data..."
python ingest/normalize.py

# Create embeddings
echo "🧠 Creating embeddings..."
python embeddings/create_embeddings.py

echo "✅ Football data update completed - $(date)"
