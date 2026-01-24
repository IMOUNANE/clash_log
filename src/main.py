import threading
import time
import os
from dotenv import load_dotenv
from serve import app
from fetch_battlelog import fetch_battlelog
from storage import save_raw
from merge import merge_battles

load_dotenv()

PLAYER_TAG = os.getenv("PLAYER_TAG")
BATTLELOG_INTERVAL_SECOND = os.getenv("BATTLELOG_INTERVAL_SECOND")

def run_get_api_cr():
    try:
        battles = fetch_battlelog(PLAYER_TAG)
        save_raw(battles)
        merge_battles(battles)
    except Exception as e:
        print("Error during run:", e)
def background_task():
      while True:
        try:
            print("Running...")
            run_get_api_cr()
        except Exception as e:
            print("Error:", e)
        time.sleep(int(BATTLELOG_INTERVAL_SECOND))

        
if __name__ == "__main__":
    t = threading.Thread(target=background_task, daemon=True)
    t.start()

    app.run(host="0.0.0.0", port=8000, debug=True)
   
