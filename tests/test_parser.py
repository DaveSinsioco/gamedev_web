"""
tests/test_parser.py
--------------------
Unit tests for csv_parser.py
"""

import csv
import io
import tempfile
from pathlib import Path

import pytest

# ---------------------------------------------------------------------------
# We monkey-patch the module's logger to silence output during tests
# ---------------------------------------------------------------------------
import logging
logging.disable(logging.CRITICAL)

from csv_parser import parse_csv, _coerce_rating, REQUIRED_FIELDS, FIELD_DEFAULTS


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _write_csv(tmp_path: Path, rows: list[dict], fieldnames: list[str] | None = None) -> Path:
    """Write a list of dicts to a temporary CSV file and return its path."""
    if fieldnames is None:
        fieldnames = list(rows[0].keys()) if rows else []
    csv_file = tmp_path / "test_games.csv"
    with csv_file.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    return csv_file


# ---------------------------------------------------------------------------
# _coerce_rating
# ---------------------------------------------------------------------------

class TestCoerceRating:
    def test_valid_float_string(self):
        assert _coerce_rating("8.5") == 8.5

    def test_valid_int_string(self):
        assert _coerce_rating("7") == 7.0

    def test_empty_string_returns_zero(self):
        assert _coerce_rating("") == 0.0

    def test_non_numeric_returns_zero(self):
        assert _coerce_rating("N/A") == 0.0

    def test_none_returns_zero(self):
        assert _coerce_rating(None) == 0.0


# ---------------------------------------------------------------------------
# parse_csv – happy-path
# ---------------------------------------------------------------------------

class TestParseCsvHappyPath:
    def test_returns_list_of_dicts(self, tmp_path):
        rows = [{"title": "Celeste", "genre": "Platformer", "release_year": "2018",
                 "rating": "9.5", "developer": "Matt Makes Games", "platform": "PC"}]
        csv_file = _write_csv(tmp_path, rows)
        result = parse_csv(csv_file)
        assert isinstance(result, list)
        assert len(result) == 1

    def test_field_values_are_correct(self, tmp_path):
        rows = [{"title": "Hollow Knight", "genre": "Metroidvania",
                 "release_year": "2017", "rating": "9.0",
                 "developer": "Team Cherry", "platform": "PC"}]
        csv_file = _write_csv(tmp_path, rows)
        record = parse_csv(csv_file)[0]
        assert record["title"] == "Hollow Knight"
        assert record["genre"] == "Metroidvania"
        assert record["release_year"] == "2017"
        assert record["rating"] == 9.0
        assert record["developer"] == "Team Cherry"

    def test_multiple_rows_parsed(self, tmp_path):
        rows = [
            {"title": "Game A", "genre": "Action", "release_year": "2020"},
            {"title": "Game B", "genre": "RPG",    "release_year": "2021"},
        ]
        csv_file = _write_csv(tmp_path, rows, fieldnames=["title", "genre", "release_year"])
        result = parse_csv(csv_file)
        assert len(result) == 2


# ---------------------------------------------------------------------------
# parse_csv – missing / optional field handling
# ---------------------------------------------------------------------------

class TestParseCsvMissingValues:
    def test_missing_optional_rating_defaults_to_zero(self, tmp_path):
        rows = [{"title": "Game X", "genre": "Puzzle", "release_year": "2019"}]
        csv_file = _write_csv(tmp_path, rows, fieldnames=["title", "genre", "release_year"])
        record = parse_csv(csv_file)[0]
        assert record["rating"] == FIELD_DEFAULTS["rating"]

    def test_missing_optional_developer_defaults(self, tmp_path):
        rows = [{"title": "Game Y", "genre": "Horror", "release_year": "2022"}]
        csv_file = _write_csv(tmp_path, rows, fieldnames=["title", "genre", "release_year"])
        record = parse_csv(csv_file)[0]
        assert record["developer"] == FIELD_DEFAULTS["developer"]

    def test_missing_required_title_skips_row(self, tmp_path):
        rows = [
            {"title": "",      "genre": "Action", "release_year": "2020"},
            {"title": "Valid", "genre": "Action", "release_year": "2020"},
        ]
        csv_file = _write_csv(tmp_path, rows)
        result = parse_csv(csv_file)
        assert len(result) == 1
        assert result[0]["title"] == "Valid"

    def test_missing_required_genre_skips_row(self, tmp_path):
        rows = [
            {"title": "Game Z", "genre": "",      "release_year": "2023"},
            {"title": "Game W", "genre": "Indie", "release_year": "2023"},
        ]
        csv_file = _write_csv(tmp_path, rows)
        result = parse_csv(csv_file)
        assert len(result) == 1

    def test_all_required_fields_missing_skips_row(self, tmp_path):
        rows = [{"title": "", "genre": "", "release_year": ""}]
        csv_file = _write_csv(tmp_path, rows)
        result = parse_csv(csv_file)
        assert result == []


# ---------------------------------------------------------------------------
# parse_csv – edge cases
# ---------------------------------------------------------------------------

class TestParseCsvEdgeCases:
    def test_file_not_found_raises(self):
        with pytest.raises(FileNotFoundError):
            parse_csv("non_existent_file.csv")

    def test_empty_csv_returns_empty_list(self, tmp_path):
        csv_file = tmp_path / "empty.csv"
        csv_file.write_text("title,genre,release_year\n", encoding="utf-8")
        result = parse_csv(csv_file)
        assert result == []

    def test_whitespace_in_title_is_stripped(self, tmp_path):
        rows = [{"title": "  Stardew Valley  ", "genre": "Simulation", "release_year": "2016"}]
        csv_file = _write_csv(tmp_path, rows)
        record = parse_csv(csv_file)[0]
        assert record["title"] == "Stardew Valley"

    def test_non_numeric_rating_defaults_to_zero(self, tmp_path):
        rows = [{"title": "Game Q", "genre": "Strategy", "release_year": "2018", "rating": "TBD"}]
        csv_file = _write_csv(tmp_path, rows)
        record = parse_csv(csv_file)[0]
        assert record["rating"] == 0.0
