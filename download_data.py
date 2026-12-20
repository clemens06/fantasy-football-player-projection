"""Download the nflverse CSVs that nfl_analysis.py and sql_queries.py read into data/raw/.

Usage: python download_data.py
Files that already exist are skipped; delete them to re-download fresh data.
"""

from pathlib import Path
from urllib.request import urlretrieve

FIRST_SEASON = 1999
LAST_SEASON = 2025

BASE_URL = "https://github.com/nflverse/nflverse-data/releases/download"
DATA_DIR = Path(__file__).parent / "data" / "raw"


def download(url, path):
    if path.exists():
        print(f"exists, skipping: {path.name}")
        return
    print(f"downloading {path.name}")
    urlretrieve(url, path)


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    download(f"{BASE_URL}/players/players.csv", DATA_DIR / "players.csv")
    for year in range(FIRST_SEASON, LAST_SEASON + 1):
        name = f"stats_player_week_{year}.csv"
        download(f"{BASE_URL}/stats_player/{name}", DATA_DIR / name)


if __name__ == "__main__":
    main()
