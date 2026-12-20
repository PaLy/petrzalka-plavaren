# 🏊‍♂️ Petržalka Swimming Pool – Occupancy Tracker

Automated occupancy tracker and live dashboard for [Petržalská plaváreň](https://petrzalka.sk/plavaren/).

## 📊 Live Dashboard
👉 **[View Live Occupancy Chart](https://paly.github.io/petrzalka-plavaren/)**

## ⚙️ How It Works
- **Data Collection (`scraper.py`):** Fetches the current visitor count for both the swimming pool (max 160) and sauna world (max 15) and appends it with a `Europe/Bratislava` timestamp to `data.csv`.
- **Automation (`.github/workflows/scrape.yml`):** Runs automatically twice every hour (at `:15` and `:45`) via GitHub Actions.
- **Visualization (`index.html`):** Hosted on GitHub Pages using Chart.js and PapaParse to display live counts and historical trends.
