# 🛡️ Clash Battle Logger 📊

A lightweight and production-ready tool to **archive your Clash Royale
battles without limits**.

The official Clash Royale API only provides access to the **last 30
battles**.\
This project removes that limitation by continuously fetching new
battles and storing them locally, allowing you to build a **complete
historical record** of your games.

The service runs in the background using **Docker**, periodically polls
the **Supercell API**, and archives each **unique battle** into a JSON
file.

------------------------------------------------------------------------

## ✨ Key Features

-   📦 **Persistent Archiving**\
    All battles are automatically saved to `data/battlelogs.json`.
    data/raw/: Contains original API responses named by timestamp


-   🐳 **Dockerized & Production Ready**\
    Clean Docker Compose setup with timezone support (`Europe/Paris`).

-   💾 **Shared Volume**\
    Data is stored on your host machine and survives container restarts
    or deletion.

-   ⚡ **Fully Automated**\
    Once launched, the logger runs silently in the background.

------------------------------------------------------------------------

## 🛠️ Setup & Configuration

### 1️⃣ Prerequisites

-   Docker & Docker Compose installed\
-   A Clash Royale API key\
    👉 https://developer.clashroyale.com

------------------------------------------------------------------------

### 2️⃣ Environment Variables

Create a `.env` file at the root of the project:

``` env
CLASH_API_KEY=your_api_key_here
PLAYER_TAG=#YOUR_TAG
BATTLELOG_INTERVAL_SECOND=300
```

------------------------------------------------------------------------

## 🚀 Deployment

Start the service in detached mode:

``` bash
docker compose up -d
```

### Useful Commands

``` bash
# View logs in real time
docker compose logs -f

# Stop the service
docker compose down
```

Battle data is stored locally in the `./data` directory.

------------------------------------------------------------------------

## 📂 Project Structure

    .
    ├── src/
    │   └── fetch_battlelog.py
    │   └── main.py
    │   └── merge.py
    │   └── serve.py
    │   └── storage.py
    ├── data/
    │   └── raw/
    │       └── *
    │   └── battleslogs_ladder.json
    │   └── battleslogs.json
    ├── compose.yaml
    ├── Dockerfile
    └── .env

------------------------------------------------------------------------
You can access the `battlelogs.json` file directly via your browser at:  localhost:8080
