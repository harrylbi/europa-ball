"""
Utility Functions
Helper functions untuk backend
"""
from typing import List, Dict
import re


def clean_text(text: str) -> str:
    """Clean and normalize text"""
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    # Remove leading/trailing whitespace
    text = text.strip()
    return text


def truncate_context(context: str, max_length: int = 3000) -> str:
    """
    Truncate context to max length while preserving complete sentences
    
    Args:
        context: Context string to truncate
        max_length: Maximum length in characters
    
    Returns:
        Truncated context
    """
    if len(context) <= max_length:
        return context
    
    # Truncate to max_length
    truncated = context[:max_length]
    
    # Find last sentence boundary
    last_period = truncated.rfind('.')
    last_newline = truncated.rfind('\n')
    
    boundary = max(last_period, last_newline)
    
    if boundary > 0:
        return truncated[:boundary + 1]
    
    return truncated


def format_league_name(league: str) -> str:
    """Normalize league name"""
    league_mapping = {
        "premier league": "Premier League",
        "epl": "Premier League",
        "la liga": "La Liga",
        "serie a": "Serie A",
        "bundesliga": "Bundesliga",
        "ligue 1": "Ligue 1",
        "ucl": "Champions League",
        "champions league": "Champions League",
    }
    
    return league_mapping.get(league.lower(), league)


def extract_team_names(text: str) -> List[str]:
    """Extract potential team names from text"""
    # Common European football teams
    common_teams = [
        "Manchester United", "Manchester City", "Liverpool", "Chelsea", "Arsenal",
        "Real Madrid", "Barcelona", "Atletico Madrid",
        "Juventus", "AC Milan", "Inter Milan", "Napoli",
        "Bayern Munich", "Borussia Dortmund",
        "PSG", "Paris Saint-Germain"
    ]
    
    found_teams = []
    text_lower = text.lower()
    
    for team in common_teams:
        if team.lower() in text_lower:
            found_teams.append(team)
    
    return found_teams


def calculate_relevance_threshold(scores: List[float], percentile: float = 0.7) -> float:
    """
    Calculate dynamic relevance threshold based on score distribution
    
    Args:
        scores: List of relevance scores
        percentile: Percentile threshold (0-1)
    
    Returns:
        Threshold value
    """
    if not scores:
        return 0.5
    
    sorted_scores = sorted(scores, reverse=True)
    index = int(len(sorted_scores) * percentile)
    
    return sorted_scores[min(index, len(sorted_scores) - 1)]


def format_statistics(stats: Dict) -> str:
    """Format statistics dictionary into readable text"""
    lines = []
    
    for key, value in stats.items():
        # Convert snake_case to Title Case
        formatted_key = key.replace('_', ' ').title()
        lines.append(f"{formatted_key}: {value}")
    
    return "\n".join(lines)


def validate_query(query: str) -> tuple[bool, str]:
    """
    Validate user query
    
    Returns:
        (is_valid, error_message)
    """
    if not query or not query.strip():
        return False, "Query tidak boleh kosong"
    
    if len(query) < 3:
        return False, "Query terlalu pendek (minimal 3 karakter)"
    
    if len(query) > 500:
        return False, "Query terlalu panjang (maksimal 500 karakter)"
    
    return True, ""


def get_league_id(league_name: str) -> int:
    """Get league ID from name"""
    league_ids = {
        "Premier League": 39,
        "La Liga": 140,
        "Serie A": 135,
        "Bundesliga": 78,
        "Ligue 1": 61,
        "Champions League": 2
    }
    
    return league_ids.get(league_name, 0)
