import json
from datetime import datetime
from pathlib import Path

RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

def save_raw(data):
    timestamp = datetime.utcnow().strftime("%Y-%m-%d_%H-%M-%S")
    path = RAW_DIR / f"{timestamp}.json"

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
