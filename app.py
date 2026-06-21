import argparse
import json
from pathlib import Path

from plugins.espn import fetch_games, fetch_golf_leaderboard
from selector import choose_featured_game
from render.preview import render_game, render_test_pattern
from render.golf import render_golf


SETTINGS_PATH = Path("config/settings.json")


def load_settings():
    return json.loads(SETTINGS_PATH.read_text())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--test-pattern", action="store_true")
    args = parser.parse_args()

    settings = load_settings()

    if args.test_pattern:
        path = "output/test_pattern.png"
        render_test_pattern(path)
        print(f"Created {path}")
        return

    path = "output/featured_preview.png"
    league = settings.get("league", "worldcup")

    if league == "golf":
        board = fetch_golf_leaderboard()
        render_golf(board, settings, path)
        print(f"Created {path}")
        print(f"{board.get('title', 'GOLF')} | golf")
        return

    games = fetch_games(league)
    game, mode = choose_featured_game(games, settings)

    if not game:
        print("No game found.")
        return

    render_game(game, mode, settings, path)
    print(f"Created {path}")
    print(f"{game.away.abbr} {game.away.score} vs {game.home.abbr} {game.home.score} | {game.detail} | mode={mode}")


if __name__ == "__main__":
    main()
