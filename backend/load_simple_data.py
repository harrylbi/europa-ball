#!/usr/bin/env python3
"""
Load Sample Data WITHOUT Embeddings
Langsung save ke ChromaDB tanpa Gemini embeddings (untuk bypass quota)
"""
import sys
import os
from pathlib import Path

# Add parent to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from datetime import datetime
from dotenv import load_dotenv
import chromadb

load_dotenv()

# Connect to ChromaDB
CHROMA_URL = os.getenv("CHROMA_URL", "http://localhost:8000")
COLLECTION_NAME = os.getenv("CHROMA_COLLECTION", "football_knowledge")

# Sample data
SAMPLE_DATA = [
    {
        "text": """Klasemen Premier League Musim 2024/2025:
1. Liverpool - 36 poin (11 menang, 3 seri, 1 kalah)
2. Arsenal - 34 poin (10 menang, 4 seri, 1 kalah)
3. Manchester City - 33 poin
4. Aston Villa - 30 poin
5. Tottenham - 26 poin
6. Manchester United - 24 poin
7. Newcastle - 24 poin
8. Chelsea - 23 poin""",
        "metadata": {"type": "standings", "league": "Premier League", "season": "2024-2025"}
    },
    {
        "text": """Klasemen La Liga Musim 2024/2025:
1. Real Madrid - 38 poin (12 menang, 2 seri)
2. Barcelona - 36 poin (11 menang, 3 seri)
3. Atletico Madrid - 34 poin
4. Athletic Bilbao - 28 poin
5. Real Sociedad - 26 poin""",
        "metadata": {"type": "standings", "league": "La Liga", "season": "2024-2025"}
    },
    {
        "text": """Top Scorers Premier League 2024/2025:
1. Erling Haaland (Manchester City) - 18 gol
2. Mohamed Salah (Liverpool) - 15 gol
3. Ollie Watkins (Aston Villa) - 12 gol
4. Cole Palmer (Chelsea) - 11 gol
5. Son Heung-min (Tottenham) - 10 gol""",
        "metadata": {"type": "top_scorers", "league": "Premier League", "season": "2024-2025"}
    },
    {
        "text": """Manchester United saat ini berada di posisi ke-6 klasemen Premier League dengan 24 poin dari 15 pertandingan (7 menang, 3 seri, 5 kalah). Mereka mencetak 22 gol dan kebobolan 18 gol.""",
        "metadata": {"type": "team_stats", "league": "Premier League", "team": "Manchester United"}
    }
]


def main():
    """Load data tanpa embeddings (untuk bypass quota)"""
    print("🚀 Loading Sample Data to ChromaDB")
    print("=" * 60)
    print("⚠️  Note: Loading WITHOUT embeddings (bypass Gemini quota)")
    print()
    
    try:
        # Connect to ChromaDB
        client = chromadb.HttpClient(host="localhost", port=8000)
        
        # Get or create collection
        try:
            collection = client.get_collection(name=COLLECTION_NAME)
            print(f"✅ Connected to existing collection: {COLLECTION_NAME}")
        except:
            collection = client.create_collection(name=COLLECTION_NAME)
            print(f"✅ Created new collection: {COLLECTION_NAME}")
        
        # Add documents without embeddings
        for i, item in enumerate(SAMPLE_DATA):
            doc_id = f"sample_{i}_{int(datetime.now().timestamp())}"
            
            # Add document (ChromaDB will use default embedding)
            collection.add(
                documents=[item["text"]],
                metadatas=[item["metadata"]],
                ids=[doc_id]
            )
            
            print(f"  ✅ Added: {item['metadata'].get('league', 'General')} - {item['metadata']['type']}")
        
        print()
        print("=" * 60)
        print(f"✅ Success! Added {len(SAMPLE_DATA)} documents")
        print(f"🔍 Collection: {COLLECTION_NAME}")
        print()
        print("💡 Try asking:")
        print("   - 'Berapa posisi Manchester United?'")
        print("   - 'Siapa top scorer Premier League?'")
        print("   - 'Klasemen La Liga?'")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
