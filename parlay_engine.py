from dataclasses import dataclass
from datetime import datetime


@dataclass
class Game:
    event_id: str
    home_team: str
    away_team: str
    commence_time: datetime
    over_under_line: float
    bookmaker_source: str


def extract_consensus_line(event):
    """Grab the first available bookmaker's totals line."""
    for bookmaker in event.get("bookmakers", []):
        for market in bookmaker.get("markets", []):
            if market["key"] == "totals":
                for outcome in market["outcomes"]:
                    if outcome["name"] == "Under":
                        return outcome["point"], bookmaker["title"]
    return None, None


def build_games_list(api_response):
    """Convert raw API response into sorted list of Game objects."""
    games = []
    for event in api_response:
        line, source = extract_consensus_line(event)
        if line is None:
            continue
        games.append(Game(
            event_id=event["id"],
            home_team=event["home_team"],
            away_team=event["away_team"],
            commence_time=datetime.fromisoformat(event["commence_time"].replace("Z", "+00:00")),
            over_under_line=line,
            bookmaker_source=source,
        ))
    games.sort(key=lambda g: g.commence_time)
    return games


def group_into_parlays(games, size):
    """Chunk games into sequential groups. Tag last group as partial if uneven."""
    parlays = []
    for i in range(0, len(games), size):
        chunk = games[i:i + size]
        parlays.append({
            "number": len(parlays) + 1,
            "games": chunk,
            "is_partial": len(chunk) < size,
        })
    return parlays
