import csv
import datetime
from zoneinfo import ZoneInfo
import re
import requests
from bs4 import BeautifulSoup

URL = "https://petrzalka.sk/plavaren/"
CSV_FILE = "data.csv"

def get_occupancy():
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(URL, headers=headers, timeout=15)
    response.raise_for_status()
    
    soup = BeautifulSoup(response.text, "html.parser")
    text = soup.get_text(" ", strip=True)
    
    pool_match = re.search(r"Plaváreň:\s*(\d+)\s*osôb", text)
    sauna_match = re.search(r"Saunový svet:\s*(\d+)\s*osôb", text)
    
    pool_count = int(pool_match.group(1)) if pool_match else None
    sauna_count = int(sauna_match.group(1)) if sauna_match else None
    
    return pool_count, sauna_count

def save_to_csv(pool, sauna):
    tz = ZoneInfo("Europe/Bratislava")
    now = datetime.datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S")
    
    file_exists = False
    try:
        with open(CSV_FILE, "r", encoding="utf-8"):
            file_exists = True
    except FileNotFoundError:
        pass

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["timestamp", "pool", "sauna"])
        writer.writerow([now, pool, sauna])

if __name__ == "__main__":
    pool, sauna = get_occupancy()
    if pool is not None:
        save_to_csv(pool, sauna)
        print(f"Saved: Pool={pool}, Sauna={sauna}")
    else:
        print("Failed to find occupancy data.")
        exit(1)
