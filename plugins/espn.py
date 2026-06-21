from datetime import datetime, timezone
from dateutil import parser as dateparser
import requests
from models import Game, Team


ENDPOINTS = {
    "worldcup": "https://site.api.espn.com/apis/site/v2/sports/soccer/fifa.world/scoreboard",
    "mlb": "https://site.api.espn.com/apis/site/v2/sports/baseball/mlb/scoreboard",
    "nfl": "https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard",
    "nhl": "https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/scoreboard",
    "nba": "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard",
}


def fetch_games(league: str):
    params = {}

    if league == "worldcup":
        from datetime import timedelta
        now = datetime.now(timezone.utc)
        start = now - timedelta(days=1)
        end = now + timedelta(days=8)
        params["dates"] = f"{start.strftime('%Y%m%d')}-{end.strftime('%Y%m%d')}"

    response = requests.get(ENDPOINTS[league], params=params, timeout=15)
    response.raise_for_status()
    return parse_games(response.json(), league)

def _safe_int(value):
    try:
        return int(value)
    except Exception:
        return None


def _team_from_competitor(raw, league):
    team = raw.get("team", {})
    abbr = (team.get("abbreviation") or team.get("shortDisplayName") or "???").upper()

    asset_folder = "flags" if league == "worldcup" else f"logos/{league}"
    return Team(
        name=team.get("displayName") or abbr,
        abbr=abbr,
        score=_safe_int(raw.get("score")),
        asset_path=f"assets/{asset_folder}/{abbr}.png",
    )


def _group_from_event(event):
    # ESPN often places group/competition notes in different locations.
    name = event.get("name", "")
    season = event.get("season", {})
    note = event.get("shortName", "")

    for item in [name, note, str(season)]:
        if "Group" in item:
            # Good enough for MVP; we can make this smarter later.
            parts = item.split("Group")
            if len(parts) > 1:
                return "Group " + parts[1].strip()[:1]
    return None


def parse_games(payload, league):
    games = []
    now = datetime.now(timezone.utc)

    for event in payload.get("events", []):
        comps = event.get("competitions", [])
        if not comps:
            continue

        comp = comps[0]
        competitors = comp.get("competitors", [])
        if len(competitors) < 2:
            continue

        home_raw = next((c for c in competitors if c.get("homeAway") == "home"), competitors[0])
        away_raw = next((c for c in competitors if c.get("homeAway") == "away"), competitors[1])

        status_type = comp.get("status", {}).get("type", {})
        state = status_type.get("state", "pre")
        detail = status_type.get("shortDetail") or status_type.get("detail") or status_type.get("description") or state

        start_time = dateparser.parse(event["date"])

        # ESPN does not reliably provide the actual final whistle timestamp.
        # Do not fake it with "now", or final-hold will never expire.
        completed_time = None

        games.append(Game(
            league=league,
            home=_team_from_competitor(home_raw, league),
            away=_team_from_competitor(away_raw, league),
            status=state,
            detail=detail,
            start_time=start_time,
            group=_group_from_event(event),
            completed_time=completed_time,
        ))

    return games

def fetch_golf_leaderboard():
    url = "https://site.api.espn.com/apis/site/v2/sports/golf/pga/scoreboard"
    data = requests.get(url, timeout=15).json()
    if not data.get("events"):
        return {"title": "GOLF", "players": []}

    event = data["events"][0]
    comp = event.get("competitions", [{}])[0]
    players = []

    for c in comp.get("competitors", [])[:16]:
        athlete = c.get("athlete", {})
        name = athlete.get("shortName") or athlete.get("displayName") or "Player"

        # Use last name only on the LED board
        if "." in name:
            name = name.split(".", 1)[1].strip()
        elif " " in name:
            name = name.split()[-1]
        score = c.get("score", "E")

        thru = ""
        lines = c.get("linescores", [])
        if lines:
            latest = lines[-1]
            holes = latest.get("linescores", [])
            if holes:
                thru = str(len(holes))
            else:
                thru = latest.get("displayValue", "")

        if not thru:
            thru = "--"

        players.append({
            "name": name.upper(),
            "score": score,
            "thru": thru,
        })

    return {
        "title": event.get("shortName") or event.get("name") or "GOLF",
        "players": players,
    }
