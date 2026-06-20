import json
import subprocess
import sys
from pathlib import Path

SETTINGS_PATH = Path("/home/scoreboard/sports/sportsmatrix_mvp/config/settings.json")

sport = sys.argv[1] if len(sys.argv) > 1 else "worldcup"

settings = json.loads(SETTINGS_PATH.read_text())
settings["league"] = sport
SETTINGS_PATH.write_text(json.dumps(settings, indent=2))

if sport == "mlb":
    subprocess.run(["sudo", "systemctl", "stop", "sportsmatrix"])
    subprocess.run(["sudo", "systemctl", "start", "mlb-scoreboard"])
elif sport == "worldcup":
    subprocess.run(["sudo", "systemctl", "stop", "mlb-scoreboard"])
    subprocess.run(["sudo", "systemctl", "start", "sportsmatrix"])
else:
    subprocess.run(["sudo", "systemctl", "stop", "mlb-scoreboard"])
    subprocess.run(["sudo", "systemctl", "restart", "sportsmatrix"])

print(f"Switched to {sport}")
