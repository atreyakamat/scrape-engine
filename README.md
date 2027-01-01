# Scrape Engine

A small Python base for browser scrapers, with HackerRank as the first site.

## What it does

- `core/`: opens a Playwright browser, gives scrapers a shared base class and saves results to CSV.
- `hacker-rank/roles_scraper.py`: collects the HackerRank roles directory, with each role's category, description, skills and link.
- `hacker-rank/scraper.py`: collects algorithm challenges with difficulty and success rate.

A sample result is in `hacker-rank/hackerrank_roles.csv`.

## Run it

```bash
pip install -r requirements.txt
playwright install chromium
python hacker-rank/main.py       # writes hackerrank_roles.csv
```

`main.py` runs the roles scraper only.

**Known issue:** `roles_scraper.py` and `scraper.py` use `from .models import …`, while `main.py` loads them as plain files. If Python reports "attempted relative import with no known parent package", change that line to `from models import …`.

## Add another site

Make a folder for the site, extend `BaseScraper` from `core/base_scraper.py`, and return dataclass items so `export_to_csv` can save them.

Check a site's terms before you scrape it.
