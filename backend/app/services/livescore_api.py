"""
Live-Score API Service
Client untuk mengakses Live-Score API (livescore-api.com)
"""
import requests
from typing import Optional, Dict, Any, List
from app.config import settings


class LiveScoreAPIClient:
    """Client untuk Live-Score API"""
    
    def __init__(self):
        self.base_url = settings.LIVESCORE_API_BASE_URL
        self.api_key = settings.LIVESCORE_API_KEY
        self.api_secret = settings.LIVESCORE_SECRET
    
    def _make_request(self, endpoint: str, params: Dict[str, Any] = None) -> Optional[Dict]:
        """Make API request"""
        if params is None:
            params = {}
            
        # Add auth params
        params["key"] = self.api_key
        params["secret"] = self.api_secret
        
        try:
            url = f"{self.base_url}/{endpoint}"
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error making request to {endpoint}: {e}")
            return None

    def get_live_scores(self, country_id: Optional[int] = None, league_id: Optional[int] = None) -> List[Dict]:
        """Get live scores"""
        params = {}
        if country_id:
            params["country"] = country_id
        if league_id:
            params["league"] = league_id
            
        data = self._make_request("scores/live.json", params)
        if data and data.get("success"):
            # Handle different response structures if necessary
            matches = data.get("data", {}).get("match", [])
            if not matches:
                # Sometimes it might be directly in data
                matches = data.get("data", [])
            return matches
        return []

    def get_all_live_scores(self) -> List[Dict]:
        """Get all live scores currently available"""
        return self.get_live_scores()

# Singleton instance
livescore_api = LiveScoreAPIClient()
