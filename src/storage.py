import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = BASE_DIR / "data"
DATA_DIR_RAW = DATA_DIR / "raw"

DATA_DIR.mkdir(exist_ok=True)
DATA_DIR_RAW.mkdir(parents=True, exist_ok=True)

def save_raw(data):
    timestamp = datetime.utcnow().strftime("%Y-%m-%d_%H-%M-%S")
    path = DATA_DIR_RAW / f"{timestamp}.json"

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
