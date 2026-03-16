import time
import requests
import config

_cache = {}
_cache_time = 0
_requests_remaining = None


def get_tournament_odds():
    global _cache, _cache_time, _requests_remaining

    now = time.time()
    if _cache and (now - _cache_time) < config.CACHE_TTL_SECONDS:
        return _cache

    params = {
        "apiKey": config.API_KEY,
        "regions": config.REGIONS,
        "markets": config.MARKETS,
        "commenceTimeFrom": config.COMMENCE_TIME_FROM,
        "commenceTimeTo": config.COMMENCE_TIME_TO,
    }

    url = f"https://api.the-odds-api.com/v4/sports/{config.SPORT}/odds/"
    resp = requests.get(url, params=params, timeout=15)
    resp.raise_for_status()

    _requests_remaining = resp.headers.get("x-requests-remaining")
    _cache = resp.json()
    _cache_time = now

    return _cache


def get_requests_remaining():
    return _requests_remaining
