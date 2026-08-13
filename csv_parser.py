"""
csv_parser.py
-------------
Parses CSV files containing game metadata and returns
a list of cleaned record dictionaries.
"""

import csv
import logging
from pathlib import Path
from typing import Any

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

# Fields that must be present (non-empty) for a record to be considered valid
REQUIRED_FIELDS = ("title", "genre", "release_year")

# Default values for optional fields when they are missing or empty
FIELD_DEFAULTS: dict[str, Any] = {
    "rating": 0.0,
    "developer": "Unknown",
    "platform": "Unknown",
    "description": "",
}


def _coerce_rating(value: str) -> float:
    """Convert a string rating to float; return 0.0 on failure."""
    try:
        return float(value)
    except (ValueError, TypeError):
        return 0.0


def parse_csv(filepath: str | Path) -> list[dict]:
    """
    Parse a CSV file and return a list of record dicts.

    Missing optional fields are filled with sensible defaults.
    Rows missing required fields are skipped with a warning.
    """
    filepath = Path(filepath)
    if not filepath.exists():
        raise FileNotFoundError(f"CSV file not found: {filepath}")

    records: list[dict] = []
    skipped = 0

    with filepath.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for line_num, row in enumerate(reader, start=2):  # 2 = first data row
            # --- handle missing required fields ---
            missing = [field for field in REQUIRED_FIELDS if not row.get(field, "").strip()]
            if missing:
                logger.warning(
                    "Line %d skipped – missing required field(s): %s",
                    line_num,
                    ", ".join(missing),
                )
                skipped += 1
                continue

            # --- fill optional field defaults ---
            record: dict[str, Any] = {
                "title": row["title"].strip(),
                "genre": row["genre"].strip(),
                "release_year": row["release_year"].strip(),
                "rating": _coerce_rating(row.get("rating", "")),
                "developer": row.get("developer", "").strip() or FIELD_DEFAULTS["developer"],
                "platform": row.get("platform", "").strip() or FIELD_DEFAULTS["platform"],
                "description": row.get("description", "").strip() or FIELD_DEFAULTS["description"],
            }
            records.append(record)

    logger.info("Parsed %d records (%d skipped) from %s", len(records), skipped, filepath)
    return records


if __name__ == "__main__":
    import sys

    target = sys.argv[1] if len(sys.argv) > 1 else "data/games.csv"
    results = parse_csv(target)
    for entry in results[:5]:
        print(entry)
