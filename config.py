import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.environ.get("THE_ODDS_API_KEY")
SPORT = "basketball_ncaab"
REGIONS = "us"
MARKETS = "totals"

# March Madness 2026 First Four + First Round window
COMMENCE_TIME_FROM = "2026-03-17T00:00:00Z"
COMMENCE_TIME_TO = "2026-03-21T23:59:59Z"

CACHE_TTL_SECONDS = 300  # 5 minutes
