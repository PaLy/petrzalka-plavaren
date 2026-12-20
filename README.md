# 🏊‍♂️ Petržalka Swimming Pool – Occupancy Tracker

Automated occupancy tracker and live dashboard for [Petržalská plaváreň](https://petrzalka.sk/plavaren/).

## 📊 Live Dashboard
👉 **[View Live Occupancy Chart](https://paly.github.io/petrzalka-plavaren/)**

## ⚙️ How It Works
- **Data Collection (`scraper.py`):** Fetches the current visitor count for both the swimming pool (max 160) and sauna world (max 15) and appends it with a `Europe/Bratislava` timestamp to `data.csv`.
- **Scheduling ([cron-job.org](https://cron-job.org)):** Sends an authenticated `POST` request to the GitHub Actions API every 30 minutes (at `:14` and `:44`) to trigger the workflow reliably on time.
- **Automation (`.github/workflows/scrape.yml`):** Executes `scraper.py` via `workflow_dispatch` and commits the updated `data.csv` back to the repository.
- **Visualization (`index.html`):** Hosted on GitHub Pages using Chart.js and PapaParse to display live counts, historical trends, hourly averages filtered by weekday, weekend, or individual day, and actual occupancy readings throughout any recorded day.
