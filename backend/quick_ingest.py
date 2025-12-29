#!/usr/bin/env python3
"""
Quick Data Ingestion - Fetch & Load to ChromaDB
Mengambil data real-time dari Football API dan langsung load ke database
"""
import sys
import os
from pathlib import Path

# Add parent to path
sys.path.insert(0, str(Path(__file__).parent.parent))

import requests
from datetime import datetime
from dotenv import load_dotenv
from app.services.retriever import retriever
from app.services.llm_client import llm_client

load_dotenv()

API_KEY = os.getenv("FOOTBALL_API_KEY")
BASE_URL = "https://v3.football.api-sports.io"

HEADERS = {
    "x-rapidapi-key": API_KEY,
    "x-rapidapi-host": "v3.football.api-sports.io"
}

# Liga utama
LEAGUES = {
    "Premier League": 39,
    "La Liga": 140,
    "Serie A": 135,
    "Bundesliga": 78,
    "Ligue 1": 61,
}

SEASON = 2024


def fetch_standings(league_id):
    """Fetch klasemen liga"""
    url = f"{BASE_URL}/standings"
    params = {"league": league_id, "season": SEASON}
    
    try:
        response = requests.get(url, headers=HEADERS, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if data.get("response"):
            return data["response"][0]["league"]["standings"][0]
        return []
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return []


def standings_to_text(standings, league_name):
    """Convert standings data to readable text"""
    texts = []
    
    text = f"Klasemen {league_name} Musim {SEASON}:\n\n"
    
    for i, team in enumerate(standings[:10], 1):  # Top 10
        t = team["team"]
        stats = team["all"]
        
        text += f"{i}. {t['name']}\n"
        text += f"   Main: {stats['played']}, Menang: {stats['win']}, "
        text += f"Seri: {stats['draw']}, Kalah: {stats['lose']}\n"
        text += f"   Gol: {stats['goals']['for']}-{stats['goals']['against']}, "
        text += f"Poin: {team['points']}\n\n"
    
    return text


def load_to_chromadb(text, metadata):
    """Load text to ChromaDB"""
    try:
        # Create embedding
        embedding = llm_client.create_embedding(text)
        
        # Add to collection
        collection = retriever.collection
        collection.add(
            embeddings=[embedding],
            documents=[text],
            metadatas=[metadata],
            ids=[f"{metadata['league']}_{metadata['type']}_{datetime.now().timestamp()}"]
        )
        return True
    except Exception as e:
        print(f"  ❌ Error loading to DB: {e}")
        return False


def main():
    """Main ingestion function"""
    print("🚀 Quick Data Ingestion - Real-time Football Data")
    print("=" * 60)
    
    if not API_KEY:
        print("❌ FOOTBALL_API_KEY not found in .env!")
        print("📝 Please add your API key from https://www.api-football.com/")
        return
    
    total_added = 0
    
    for league_name, league_id in LEAGUES.items():
        print(f"\n📊 Fetching {league_name}...")
        
        # Fetch standings
        standings = fetch_standings(league_id)
        
        if standings:
            # Convert to text
            text = standings_to_text(standings, league_name)
            
            # Metadata
            metadata = {
                "type": "standings",
                "league": league_name,
                "season": SEASON,
                "fetched_at": datetime.now().isoformat(),
                "source": "api-football"
            }
            
            # Load to ChromaDB
            print(f"  💾 Loading to ChromaDB...")
            if load_to_chromadb(text, metadata):
                print(f"  ✅ Successfully added {league_name} standings to database")
                total_added += 1
            else:
                print(f"  ❌ Failed to add {league_name}")
        else:
            print(f"  ⚠️  No data retrieved for {league_name}")
    
    print("\n" + "=" * 60)
    print(f"✅ Ingestion Complete!")
    print(f"📊 Total datasets added: {total_added}/{len(LEAGUES)}")
    print(f"🔍 Database now has real-time standings data")
    print("\n💡 Now you can ask questions like:")
    print("   - 'Berapa posisi Manchester United di klasemen?'")
    print("   - 'Siapa yang memimpin La Liga?'")
    print("   - 'Klasemen Serie A saat ini?'")


if __name__ == "__main__":
    main()
