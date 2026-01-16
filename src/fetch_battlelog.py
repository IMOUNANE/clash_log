import requests
import os
from dotenv import load_dotenv


load_dotenv()
API_URL = "https://api.clashroyale.com/v1/players/{tag}/battlelog"

def fetch_battlelog(player_tag: str):
    url = API_URL.format(tag=player_tag.replace("#", "%23"))
    headers = {
        "Authorization": f"Bearer {os.getenv('CLASH_API_KEY')}"
    }

    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    return response.json()
