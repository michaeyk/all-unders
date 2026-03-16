from flask import Flask, render_template, request
from odds_client import get_tournament_odds, get_requests_remaining
from parlay_engine import build_games_list, group_into_parlays

app = Flask(__name__)

# Pre-fetch odds on startup so first visitor doesn't wait
with app.app_context():
    try:
        get_tournament_odds()
    except Exception:
        pass


@app.route("/")
def index():
    try:
        raw = get_tournament_odds()
        games = build_games_list(raw)
    except Exception as e:
        return render_template("index.html", games=[], error=str(e))

    return render_template("index.html", games=games, error=None)


@app.route("/parlays")
def parlays():
    size = request.args.get("size", 4, type=int)
    size = max(2, min(size, 16))

    try:
        raw = get_tournament_odds()
        games = build_games_list(raw)
    except Exception as e:
        return render_template("parlays.html", parlays=[], games=[], size=size, error=str(e))

    parlay_groups = group_into_parlays(games, size)
    return render_template(
        "parlays.html",
        parlays=parlay_groups,
        games=games,
        size=size,
        error=None,
        requests_remaining=get_requests_remaining(),
    )
