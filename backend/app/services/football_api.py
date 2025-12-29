"""
Football API Service
Client untuk mengakses API-Football
"""
import requests
from typing import Optional, Dict, Any
from app.config import settings


class FootballAPIClient:
    """Client untuk Football API"""
    
    def __init__(self):
        self.base_url = settings.FOOTBALL_API_BASE_URL
        self.headers = {
            "x-rapidapi-key": settings.FOOTBALL_API_KEY,
            "x-rapidapi-host": "v3.football.api-sports.io"
        }
    
    def _make_request(self, endpoint: str, params: Dict[str, Any]) -> Optional[Dict]:
        """Make API request"""
        try:
            url = f"{self.base_url}/{endpoint}"
            response = requests.get(url, headers=self.headers, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error making request to {endpoint}: {e}")
            return None
    
    def get_team_info(self, team_id: int) -> Optional[Dict]:
        """Get team information"""
        return self._make_request("teams", {"id": team_id})
    
    def get_team_statistics(self, team_id: int, league_id: int, season: int = 2024) -> Optional[Dict]:
        """Get team statistics"""
        return self._make_request(
            "teams/statistics",
            {"team": team_id, "league": league_id, "season": season}
        )
    
    def get_standings(self, league_id: int, season: int = 2024) -> Optional[Dict]:
        """Get league standings"""
        return self._make_request(
            "standings",
            {"league": league_id, "season": season}
        )
    
    def get_fixtures(self, league_id: int, season: int = 2024, last_n: int = 10) -> Optional[Dict]:
        """Get fixtures"""
        return self._make_request(
            "fixtures",
            {"league": league_id, "season": season, "last": last_n}
        )
    
    def get_h2h(self, team1_id: int, team2_id: int, last_n: int = 10) -> Optional[Dict]:
        """Get head-to-head"""
        return self._make_request(
            "fixtures/headtohead",
            {"h2h": f"{team1_id}-{team2_id}", "last": last_n}
        )
    
    def get_top_scorers(self, league_id: int, season: int = 2024) -> Optional[Dict]:
        """Get top scorers"""
        return self._make_request(
            "players/topscorers",
            {"league": league_id, "season": season}
        )
    
    def search_team(self, team_name: str) -> Optional[Dict]:
        """Search team by name"""
        return self._make_request("teams", {"search": team_name})


# Singleton instance
football_api = FootballAPIClient()
