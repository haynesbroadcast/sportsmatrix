import json
import subprocess
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, send_file

app = Flask(__name__)

SETTINGS_PATH = Path("config/settings.json")
PREVIEW_PATH = Path("output/featured_preview.png")

SPORTS = {
    "worldcup": "World Cup",
    "nfl": "NFL (Coming Soon)",
    "mlb": "MLB",
    "golf": "Golf",
    "nba": "NBA (Coming Soon)",
    "nhl": "NHL (Coming Soon)",
}

def load_settings():
    return json.loads(SETTINGS_PATH.read_text())

def save_settings(settings):
    SETTINGS_PATH.write_text(json.dumps(settings, indent=2))

def service_status(league="worldcup"):
    service = "mlb-scoreboard" if league == "mlb" else "sportsmatrix"
    result = subprocess.run(
        ["systemctl", "is-active", service],
        capture_output=True,
        text=True
    )
    return result.stdout.strip()

@app.route("/", methods=["GET", "POST"])
def index():
    settings = load_settings()

    if request.method == "POST":
        sport = request.form.get("sport", settings.get("league", "worldcup"))
        brightness = int(request.form.get("brightness", settings.get("brightness", 100)))

        settings["league"] = sport
        settings["brightness"] = brightness
        save_settings(settings)

        subprocess.run([
            "/home/scoreboard/sports/sportsmatrix_mvp/.venv/bin/python",
            "/home/scoreboard/sports/sportsmatrix_mvp/switch_sport.py",
            sport
        ])
        return redirect(url_for("index"))

    return render_template(
        "index.html",
        settings=settings,
        sports=SPORTS,
        status=service_status(settings.get("league", "worldcup")),
        current_league=settings.get("league", "worldcup"),
    )

@app.route("/preview.png")
def preview():
    return send_file(PREVIEW_PATH, mimetype="image/png")

@app.route("/restart", methods=["POST"])
def restart():
    subprocess.run(["sudo", "systemctl", "restart", "sportsmatrix"])
    return redirect(url_for("index"))
@app.route("/test-pattern", methods=["POST"])
def test_pattern():
    subprocess.run(["sudo", "systemctl", "stop", "sportsmatrix"])
    subprocess.run([
        "sudo",
        "/home/scoreboard/sports/sportsmatrix_mvp/.venv/bin/python",
        "/home/scoreboard/sports/sportsmatrix_mvp/show_image.py"
    ])
    subprocess.run(["sudo", "systemctl", "start", "sportsmatrix"])
    return redirect(url_for("index"))
@app.route("/refresh", methods=["POST"])
def refresh():
    subprocess.run(["sudo", "systemctl", "restart", "sportsmatrix"])
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
