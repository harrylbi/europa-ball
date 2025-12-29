"""
Data Normalizer
Mengubah raw data dari API menjadi format yang siap untuk embedding
"""
import json
import os
from datetime import datetime


def normalize_standings(standings_data):
    """Normalize standings data menjadi text chunks"""
    chunks = []
    
    if not standings_data or "response" not in standings_data:
        return chunks
    
    for response in standings_data["response"]:
        league = response.get("league", {})
        league_name = league.get("name", "Unknown League")
        season = league.get("season", "Unknown")
        
        for standing_group in league.get("standings", []):
            for team_standing in standing_group:
                team = team_standing.get("team", {})
                team_name = team.get("name", "Unknown Team")
                
                # Create detailed text chunk
                chunk = f"""
Liga: {league_name}
Musim: {season}
Tim: {team_name}
Posisi: {team_standing.get('rank')}
Poin: {team_standing.get('points')}
Main: {team_standing.get('all', {}).get('played', 0)} pertandingan
Menang: {team_standing.get('all', {}).get('win', 0)}
Seri: {team_standing.get('all', {}).get('draw', 0)}
Kalah: {team_standing.get('all', {}).get('lose', 0)}
Gol Dicetak: {team_standing.get('all', {}).get('goals', {}).get('for', 0)}
Gol Kebobolan: {team_standing.get('all', {}).get('goals', {}).get('against', 0)}
Selisih Gol: {team_standing.get('goalsDiff', 0)}
Forma: {team_standing.get('form', 'N/A')}
                """.strip()
                
                chunks.append({
                    "type": "standing",
                    "league": league_name,
                    "season": season,
                    "team": team_name,
                    "text": chunk,
                    "metadata": {
                        "rank": team_standing.get('rank'),
                        "points": team_standing.get('points'),
                        "team_id": team.get('id')
                    }
                })
    
    return chunks


def normalize_fixtures(fixtures_data):
    """Normalize fixtures data menjadi text chunks"""
    chunks = []
    
    if not fixtures_data or "response" not in fixtures_data:
        return chunks
    
    for fixture in fixtures_data["response"]:
        fixture_info = fixture.get("fixture", {})
        league = fixture.get("league", {})
        teams = fixture.get("teams", {})
        goals = fixture.get("goals", {})
        score = fixture.get("score", {})
        
        home_team = teams.get("home", {}).get("name", "Unknown")
        away_team = teams.get("away", {}).get("name", "Unknown")
        
        date = fixture_info.get("date", "")
        if date:
            try:
                date_obj = datetime.fromisoformat(date.replace("Z", "+00:00"))
                date_formatted = date_obj.strftime("%d %B %Y, %H:%M")
            except:
                date_formatted = date
        else:
            date_formatted = "Unknown"
        
        status = fixture_info.get("status", {}).get("long", "Scheduled")
        
        # Create match chunk
        chunk = f"""
Pertandingan: {home_team} vs {away_team}
Liga: {league.get('name', 'Unknown')}
Tanggal: {date_formatted}
Status: {status}
Skor: {goals.get('home', '-')} - {goals.get('away', '-')}
Babak Pertama: {score.get('halftime', {}).get('home', '-')} - {score.get('halftime', {}).get('away', '-')}
Venue: {fixture_info.get('venue', {}).get('name', 'Unknown')}
        """.strip()
        
        chunks.append({
            "type": "fixture",
            "league": league.get('name', 'Unknown'),
            "home_team": home_team,
            "away_team": away_team,
            "text": chunk,
            "metadata": {
                "fixture_id": fixture_info.get('id'),
                "date": date,
                "status": status
            }
        })
    
    return chunks


def normalize_top_scorers(scorers_data):
    """Normalize top scorers data menjadi text chunks"""
    chunks = []
    
    if not scorers_data or "response" not in scorers_data:
        return chunks
    
    for scorer in scorers_data["response"]:
        player = scorer.get("player", {})
        statistics = scorer.get("statistics", [{}])[0]
        team = statistics.get("team", {})
        goals = statistics.get("goals", {})
        
        chunk = f"""
Pemain: {player.get('name', 'Unknown')}
Tim: {team.get('name', 'Unknown')}
Posisi: {statistics.get('games', {}).get('position', 'Unknown')}
Gol: {goals.get('total', 0)}
Assist: {statistics.get('goals', {}).get('assists', 0)}
Penalti: {goals.get('penalty', 0)}
Pertandingan: {statistics.get('games', {}).get('appearences', 0)}
Rating: {statistics.get('games', {}).get('rating', 'N/A')}
Kebangsaan: {player.get('nationality', 'Unknown')}
Umur: {player.get('age', 'Unknown')}
        """.strip()
        
        chunks.append({
            "type": "player_stats",
            "player": player.get('name', 'Unknown'),
            "team": team.get('name', 'Unknown'),
            "text": chunk,
            "metadata": {
                "player_id": player.get('id'),
                "goals": goals.get('total', 0),
                "team_id": team.get('id')
            }
        })
    
    return chunks


def normalize_all_data(input_file, output_file):
    """Normalize semua data dari raw JSON"""
    print(f"📖 Reading {input_file}...")
    
    with open(input_file, "r", encoding="utf-8") as f:
        raw_data = json.load(f)
    
    all_chunks = []
    
    for league_name, league_data in raw_data.get("leagues", {}).items():
        print(f"\n🔄 Normalizing {league_name}...")
        
        # Normalize standings
        if league_data.get("standings"):
            standing_chunks = normalize_standings(league_data["standings"])
            all_chunks.extend(standing_chunks)
            print(f"  ✓ {len(standing_chunks)} standing chunks")
        
        # Normalize fixtures
        if league_data.get("fixtures"):
            fixture_chunks = normalize_fixtures(league_data["fixtures"])
            all_chunks.extend(fixture_chunks)
            print(f"  ✓ {len(fixture_chunks)} fixture chunks")
        
        # Normalize top scorers
        if league_data.get("top_scorers"):
            scorer_chunks = normalize_top_scorers(league_data["top_scorers"])
            all_chunks.extend(scorer_chunks)
            print(f"  ✓ {len(scorer_chunks)} player chunks")
    
    # Save normalized data
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    output_data = {
        "metadata": raw_data.get("metadata", {}),
        "total_chunks": len(all_chunks),
        "chunks": all_chunks
    }
    
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)
    
    print(f"\n✅ Normalization completed!")
    print(f"📊 Total chunks: {len(all_chunks)}")
    print(f"💾 Saved to: {output_file}")


def main():
    """Main function"""
    import sys
    
    if len(sys.argv) < 2:
        # Default files
        input_file = "data/raw/football_data_2024.json"
        output_file = "data/normalized/football_chunks.json"
    else:
        input_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else "data/normalized/football_chunks.json"
    
    if not os.path.exists(input_file):
        print(f"❌ Error: Input file not found: {input_file}")
        return
    
    normalize_all_data(input_file, output_file)


if __name__ == "__main__":
    main()
