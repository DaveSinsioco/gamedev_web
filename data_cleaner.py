"""
data_cleaner.py
---------------
Cleans and normalises raw game records before they are stored
or served by the application.
"""

import re
import logging
from typing import Any

logger = logging.getLogger(__name__)

# Characters that are not allowed in a title string
_INVALID_TITLE_CHARS = re.compile(r"[^\w\s\-\:\'\.\,\!\?]", re.UNICODE)


# ---------------------------------------------------------------------------
# Individual field cleaners
# ---------------------------------------------------------------------------

def clean_title(title: str) -> str:
    """Strip invalid characters and normalise whitespace in a title."""
    title = _INVALID_TITLE_CHARS.sub("", title)
    return " ".join(title.split())


def clean_year(year: Any) -> int | None:
    """Convert release_year to an integer; return None if unparseable."""
    try:
        return int(str(year).strip())
    except (ValueError, TypeError):
        return None


def clean_rating(rating: Any) -> float:
    """Clamp rating to [0.0, 10.0] and round to one decimal place."""
    try:
        value = float(rating)
    except (ValueError, TypeError):
        return 0.0
    return round(max(0.0, min(10.0, value)), 1)


# ---------------------------------------------------------------------------
# Record-level cleaner (refactored: single loop, no nested loops)
# ---------------------------------------------------------------------------

# Maps each field name to its cleaner function
_FIELD_CLEANERS: dict[str, Any] = {
    "title": clean_title,
    "release_year": clean_year,
    "rating": clean_rating,
}


def clean_record(record: dict) -> dict:
    """
    Apply field-specific cleaners to a single record dict.

    Unrecognised fields are passed through unchanged so no data is silently
    dropped.
    """
    return {
        key: _FIELD_CLEANERS[key](value) if key in _FIELD_CLEANERS else value
        for key, value in record.items()
    }


def clean_dataset(records: list[dict]) -> list[dict]:
    """
    Clean an entire list of records in a single pass.

    Records whose title becomes empty after cleaning are discarded.
    """
    cleaned: list[dict] = []
    discarded = 0

    for record in records:
        result = clean_record(record)
        if not result.get("title"):
            logger.warning("Discarding record with empty title after cleaning: %s", record)
            discarded += 1
            continue
        cleaned.append(result)

    logger.info(
        "clean_dataset: %d records cleaned, %d discarded.", len(cleaned), discarded
    )
    return cleaned


if __name__ == "__main__":
    sample = [
        {"title": "  Hollow Knight!! ", "genre": "Metroidvania", "release_year": "2017", "rating": "9.3"},
        {"title": "", "genre": "RPG", "release_year": "bad", "rating": None},
        {"title": "Celeste", "genre": "Platformer", "release_year": "2018", "rating": "11.0"},
    ]
    for item in clean_dataset(sample):
        print(item)
