#!/usr/bin/env python3
"""
Mock Data Ingestion - Sample Football Data
Mengisi database dengan sample data untuk testing
"""
import sys
import os
from pathlib import Path

# Add parent to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from datetime import datetime
from dotenv import load_dotenv
from app.services.retriever import retriever
from app.services.llm_client import llm_client

load_dotenv()

# Sample standings data (realistic but mock)
MOCK_DATA = {
    "Premier League": """
Klasemen Premier League Musim 2024/2025:

1. Liverpool
   Main: 15, Menang: 11, Seri: 3, Kalah: 1
   Gol: 32-12, Poin: 36
   
2. Arsenal
   Main: 15, Menang: 10, Seri: 4, Kalah: 1
   Gol: 30-14, Poin: 34
   
3. Manchester City
   Main: 15, Menang: 10, Seri: 3, Kalah: 2
   Gol: 33-18, Poin: 33
   
4. Aston Villa
   Main: 15, Menang: 9, Seri: 3, Kalah: 3
   Gol: 28-22, Poin: 30
   
5. Tottenham Hotspur
   Main: 15, Menang: 8, Seri: 2, Kalah: 5
   Gol: 31-19, Poin: 26
   
6. Manchester United
   Main: 15, Menang: 7, Seri: 3, Kalah: 5
   Gol: 22-18, Poin: 24
   
7. Newcastle United
   Main: 15, Menang: 7, Seri: 3, Kalah: 5
   Gol: 24-21, Poin: 24
   
8. Chelsea
   Main: 15, Menang: 6, Seri: 5, Kalah: 4
   Gol: 26-20, Poin: 23
""",
    
    "La Liga": """
Klasemen La Liga Musim 2024/2025:

1. Real Madrid
   Main: 16, Menang: 12, Seri: 2, Kalah: 2
   Gol: 34-14, Poin: 38
   
2. Barcelona
   Main: 16, Menang: 11, Seri: 3, Kalah: 2
   Gol: 38-16, Poin: 36
   
3. Atletico Madrid
   Main: 16, Menang: 10, Seri: 4, Kalah: 2
   Gol: 28-14, Poin: 34
   
4. Athletic Bilbao
   Main: 16, Menang: 8, Seri: 4, Kalah: 4
   Gol: 24-18, Poin: 28
   
5. Real Sociedad
   Main: 16, Menang: 7, Seri: 5, Kalah: 4
   Gol: 22-19, Poin: 26
""",
    
    "Serie A": """
Klasemen Serie A Musim 2024/2025:

1. Inter Milan
   Main: 15, Menang: 12, Seri: 1, Kalah: 2
   Gol: 38-16, Poin: 37
   
2. Juventus
   Main: 15, Menang: 10, Seri: 4, Kalah: 1
   Gol: 28-10, Poin: 34
   
3. AC Milan
   Main: 15, Menang: 10, Seri: 3, Kalah: 2
   Gol: 30-16, Poin: 33
   
4. Napoli
   Main: 15, Menang: 9, Seri: 3, Kalah: 3
   Gol: 26-14, Poin: 30
   
5. Fiorentina
   Main: 15, Menang: 8, Seri: 4, Kalah: 3
   Gol: 25-15, Poin: 28
""",
    
    "Bundesliga": """
Klasemen Bundesliga Musim 2024/2025:

1. Bayern Munich
   Main: 13, Menang: 10, Seri: 2, Kalah: 1
   Gol: 38-14, Poin: 32
   
2. Bayer Leverkusen
   Main: 13, Menang: 9, Seri: 3, Kalah: 1
   Gol: 32-16, Poin: 30
   
3. RB Leipzig
   Main: 13, Menang: 8, Seri: 3, Kalah: 2
   Gol: 26-14, Poin: 27
   
4. Borussia Dortmund
   Main: 13, Menang: 7, Seri: 4, Kalah: 2
   Gol: 28-18, Poin: 25
""",

    "Players": """
Top Scorers Premier League 2024/2025:

1. Erling Haaland (Manchester City) - 18 gol
2. Mo Salah (Liverpool) - 15 gol
3. Ollie Watkins (Aston Villa) - 12 gol
4. Cole Palmer (Chelsea) - 11 gol  
5. Son Heung-min (Tottenham) - 10 gol
""",

    "Champions": """
Informasi Liga Champions 2024/2025:

Grup A - Posisi Teratas:
- Bayern Munich (12 poin)
- Manchester United (9 poin)

Grup B - Posisi Teratas:
- Real Madrid (13 poin)
- Inter Milan (10 poin)

Grup C - Posisi Teratas:
- Manchester City (15 poin)
- RB Leipzig (8 poin)
"""
}


def load_to_chromadb(text, metadata):
    """Load text to ChromaDB"""
    try:
        # Create embedding
        print(f"  🔄 Creating embedding...")
        embedding = llm_client.create_embedding(text)
        
        # Add to collection
        collection = retriever.collection
        doc_id = f"{metadata['league']}_{metadata['type']}_{int(datetime.now().timestamp())}"
        
        collection.add(
            embeddings=[embedding],
            documents=[text],
            metadatas=[metadata],
            ids=[doc_id]
        )
        return True
    except Exception as e:
        print(f"  ❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Main ingestion function"""
    print("🚀 Mock Data Ingestion - Sample Football Data")
    print("=" * 60)
    print("📝 Loading realistic sample data for testing...")
    print()
    
    total_added = 0
    
    for league_name, text in MOCK_DATA.items():
        print(f"📊 Loading {league_name}...")
        
        # Metadata
        metadata = {
            "type": "standings" if league_name != "Players" and league_name != "Champions" else "statistics",
            "league": league_name,
            "season": "2024-2025",
            "fetched_at": datetime.now().isoformat(),
            "source": "sample_data"
        }
        
        # Load to ChromaDB
        if load_to_chromadb(text, metadata):
            print(f"  ✅ Successfully added {league_name} data")
            total_added += 1
        else:
            print(f"  ❌ Failed to add {league_name}")
        
        print()
    
    print("=" * 60)
    print(f"✅ Ingestion Complete!")
    print(f"📊 Total datasets added: {total_added}/{len(MOCK_DATA)}")
    print(f"🔍 Database now has sample football data")
    print("\n💡 Try asking:")
    print("   - 'Berapa posisi Manchester United di klasemen Premier League?'")
    print("   - 'Siapa yang memimpin La Liga?'")
    print("   - 'Top scorer Premier League?'")
    print("   - 'Klasemen Serie A?'")


if __name__ == "__main__":
    main()
