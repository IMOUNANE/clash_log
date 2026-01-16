import json
from pathlib import Path
from datetime import datetime

# Folders / files
DATA_DIR = Path("data")
DATA_DIR_RAW = Path("data/raw")
DATA_DIR.mkdir(exist_ok=True)
DATA_DIR_RAW.mkdir(exist_ok=True)

AGGREGATED_ALL = DATA_DIR / "battlelogs.json"
AGGREGATED_LADDER = DATA_DIR / "battlelogs_ladder.json"

def save_battlelog_copy(new_battles):
    """Create a timestamped copy of the raw response"""
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    copy_path = DATA_DIR_RAW / f"{timestamp}.json"
    with open(copy_path, "w", encoding="utf-8") as f:
        json.dump(new_battles, f, ensure_ascii=False, indent=2)

def merge_battles(new_battles):
    """Update global and Ladder files"""
    # --- 1. Save raw copy ---
    save_battlelog_copy(new_battles)

    # --- 2. Merge all battles ---
    existing_all = []
    if AGGREGATED_ALL.exists():
        with open(AGGREGATED_ALL, "r", encoding="utf-8") as f:
            existing_all = json.load(f)

    battle_map_all = {}
    for battle in existing_all + new_battles:
        key = f"{battle['battleTime']}_{battle['team'][0]['tag']}"
        battle_map_all[key] = battle

    merged_all = sorted(
        battle_map_all.values(),
        key=lambda b: b["battleTime"],
        reverse=True
    )

    with open(AGGREGATED_ALL, "w", encoding="utf-8") as f:
        json.dump(merged_all, f, ensure_ascii=False, indent=2)

    # --- 3. Merge only Ladder battles ---
    ladder_battles = [b for b in new_battles if b.get("gameMode", {}).get("name") == "Ladder"]

    existing_ladder = []
    if AGGREGATED_LADDER.exists():
        with open(AGGREGATED_LADDER, "r", encoding="utf-8") as f:
            existing_ladder = json.load(f)

    battle_map_ladder = {}
    for battle in existing_ladder + ladder_battles:
        key = f"{battle['battleTime']}_{battle['team'][0]['tag']}"
        battle_map_ladder[key] = battle

    merged_ladder = sorted(
        battle_map_ladder.values(),
        key=lambda b: b["battleTime"],
        reverse=True
    )

    with open(AGGREGATED_LADDER, "w", encoding="utf-8") as f:
        json.dump(merged_ladder, f, ensure_ascii=False, indent=2)
