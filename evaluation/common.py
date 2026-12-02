import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "app_snapshot"
def load_json(name):
    return json.loads((ROOT / "datasets" / name).read_text(encoding="utf-8"))
def require_snapshot():
    paths = [SNAPSHOT/"tools.py", SNAPSHOT/"guardrails.py", SNAPSHOT/"data/hr_policy.md",
             SNAPSHOT/"data/it_policy.md", SNAPSHOT/"client/mcp_client.py", SNAPSHOT/"server/mcp_server.py"]
    missing = [str(p.relative_to(ROOT)) for p in paths if not p.exists()]
    if missing:
        raise FileNotFoundError("Snapshot incomplete. Missing: " + ", ".join(missing))
