"""
Football Data Fetcher
Mengambil data dari API-Football untuk berbagai liga Eropa
"""
import os
import json
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("FOOTBALL_API_KEY")
BASE_URL = "https://v3.football.api-sports.io"

HEADERS = {
    "x-rapidapi-key": API_KEY,
    "x-rapidapi-host": "v3.football.api-sports.io"
}

# Liga Eropa utama
LEAGUES = {
    "Premier League": 39,
    "La Liga": 140,
    "Serie A": 135,
    "Bundesliga": 78,
    "Ligue 1": 61,
    "Champions League": 2
}

CURRENT_SEASON = 2024


def fetch_league_standings(league_id, season=CURRENT_SEASON):
    """Fetch standings untuk liga tertentu"""
    url = f"{BASE_URL}/standings"
    params = {"league": league_id, "season": season}
    
    try:
        response = requests.get(url, headers=HEADERS, params=params)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching standings for league {league_id}: {e}")
        return None


def fetch_team_info(team_id):
    """Fetch informasi detail tim"""
    url = f"{BASE_URL}/teams"
    params = {"id": team_id}
    
    try:
        response = requests.get(url, headers=HEADERS, params=params)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching team {team_id}: {e}")
        return None


def fetch_team_statistics(team_id, league_id, season=CURRENT_SEASON):
    """Fetch statistik tim dalam liga tertentu"""
    url = f"{BASE_URL}/teams/statistics"
    params = {"team": team_id, "league": league_id, "season": season}
    
    try:
        response = requests.get(url, headers=HEADERS, params=params)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching team stats {team_id}: {e}")
        return None


def fetch_fixtures(league_id, season=CURRENT_SEASON, last_n=20):
    """Fetch jadwal/hasil pertandingan"""
    url = f"{BASE_URL}/fixtures"
    params = {"league": league_id, "season": season, "last": last_n}
    
    try:
        response = requests.get(url, headers=HEADERS, params=params)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching fixtures for league {league_id}: {e}")
        return None


def fetch_h2h(team1_id, team2_id, last_n=10):
    """Fetch head-to-head antara 2 tim"""
    url = f"{BASE_URL}/fixtures/headtohead"
    params = {"h2h": f"{team1_id}-{team2_id}", "last": last_n}
    
    try:
        response = requests.get(url, headers=HEADERS, params=params)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching H2H {team1_id} vs {team2_id}: {e}")
        return None


def fetch_top_scorers(league_id, season=CURRENT_SEASON):
    """Fetch top scorers liga"""
    url = f"{BASE_URL}/players/topscorers"
    params = {"league": league_id, "season": season}
    
    try:
        response = requests.get(url, headers=HEADERS, params=params)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching top scorers for league {league_id}: {e}")
        return None


def save_data(data, filename):
    """Simpan data ke file JSON"""
    os.makedirs("data/raw", exist_ok=True)
    filepath = f"data/raw/{filename}"
    
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Saved: {filepath}")


def main():
    """Main function untuk fetch semua data"""
    print("🚀 Starting Football Data Ingestion...")
    print(f"📅 Season: {CURRENT_SEASON}")
    
    all_data = {
        "metadata": {
            "fetched_at": datetime.now().isoformat(),
            "season": CURRENT_SEASON
        },
        "leagues": {}
    }
    
    for league_name, league_id in LEAGUES.items():
        print(f"\n📊 Fetching {league_name}...")
        
        league_data = {
            "id": league_id,
            "name": league_name,
            "standings": None,
            "fixtures": None,
            "top_scorers": None
        }
        
        # Fetch standings
        standings = fetch_league_standings(league_id)
        if standings:
            league_data["standings"] = standings
            print(f"  ✓ Standings fetched")
        
        # Fetch fixtures
        fixtures = fetch_fixtures(league_id)
        if fixtures:
            league_data["fixtures"] = fixtures
            print(f"  ✓ Fixtures fetched")
        
        # Fetch top scorers
        top_scorers = fetch_top_scorers(league_id)
        if top_scorers:
            league_data["top_scorers"] = top_scorers
            print(f"  ✓ Top scorers fetched")
        
        all_data["leagues"][league_name] = league_data
    
    # Save all data
    save_data(all_data, f"football_data_{CURRENT_SEASON}.json")
    
    print("\n✅ Data ingestion completed!")
    print(f"📁 Data saved to: data/raw/football_data_{CURRENT_SEASON}.json")


if __name__ == "__main__":
    main()
