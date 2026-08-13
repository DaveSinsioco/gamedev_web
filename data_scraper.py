"""
data_scraper.py
---------------
Scrapes game project data from a given source URL and saves
the results to a local JSON file.
"""

import json
import time
import logging
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

BASE_URL = "https://api.example.com/games"
OUTPUT_FILE = "data/scraped_games.json"
REQUEST_DELAY = 1.0  # seconds between requests


def fetch_page(url: str, retries: int = 3) -> dict:
    """Fetch JSON data from the given URL with retry logic."""
    headers = {"User-Agent": "GameDevScraper/1.0"}
    for attempt in range(1, retries + 1):
        try:
            req = Request(url, headers=headers)
            with urlopen(req, timeout=10) as response:
                raw = response.read()
                return json.loads(raw)
        except HTTPError as e:
            logger.warning("HTTP %s on attempt %d for %s", e.code, attempt, url)
        except URLError as e:
            logger.warning("URL error on attempt %d for %s: %s", attempt, url, e.reason)
        except json.JSONDecodeError as e:
            logger.error("Failed to decode JSON from %s: %s", url, e)
            break
        if attempt < retries:
            time.sleep(REQUEST_DELAY * attempt)
    return {}


def scrape_games(base_url: str = BASE_URL, pages: int = 5) -> list[dict]:
    """Scrape multiple pages of game data and return a combined list."""
    all_games: list[dict] = []
    for page in range(1, pages + 1):
        url = f"{base_url}?page={page}"
        logger.info("Scraping page %d: %s", page, url)
        data = fetch_page(url)
        items = data.get("results", [])
        if not items:
            logger.info("No more results at page %d. Stopping.", page)
            break
        all_games.extend(items)
        time.sleep(REQUEST_DELAY)
    logger.info("Total games scraped: %d", len(all_games))
    return all_games


def save_to_json(data: list[dict], filepath: str = OUTPUT_FILE) -> None:
    """Persist scraped data to a JSON file."""
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    logger.info("Saved %d records to %s", len(data), filepath)


if __name__ == "__main__":
    games = scrape_games()
    if games:
        save_to_json(games)
    else:
        logger.warning("No data scraped. Output file was not created.")
