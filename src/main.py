import time
import os
import threading
from dotenv import load_dotenv
from serve import start_server
from fetch_battlelog import fetch_battlelog
from storage import save_raw
from merge import merge_battles

load_dotenv()

PLAYER_TAG = os.getenv("PLAYER_TAG")
BATTLELOG_INTERVAL_SECOND = os.getenv("BATTLELOG_INTERVAL_SECOND")



def run():
    try:
        battles = fetch_battlelog(PLAYER_TAG)
        save_raw(battles)
        merge_battles(battles)
    except Exception as e:
        print("Error during run:", e)
        
if __name__ == "__main__":
    server_thread = threading.Thread(target=start_server, daemon=True)
    server_thread.start()
    while True:
        try:
            run()
        except Exception as e:
            print("Error:", e)
        time.sleep(int(BATTLELOG_INTERVAL_SECOND))
