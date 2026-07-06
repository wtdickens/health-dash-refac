"""Utility helpers for import pipelines."""

from __future__ import annotations

from csv import DictReader
from pathlib import Path


def read_csv_records(path: str | Path) -> list[dict[str, str]]:
	"""Read a CSV file into a list of dict records."""
	csv_path = Path(path)
	with csv_path.open("r", encoding="utf-8", newline="") as handle:
		return list(DictReader(handle))


def ensure_required_columns(
	records: list[dict[str, str]],
	required_columns: list[str],
) -> None:
	"""Raise ValueError if any required column is absent from the records."""
	if not records:
		raise ValueError("No records were provided.")

	header = set(records[0].keys())
	missing = [col for col in required_columns if col not in header]
	if missing:
		raise ValueError(f"Missing required columns: {', '.join(missing)}")


def to_int(value: str | int | None, default: int = 0) -> int:
	"""Convert a value to int with a fallback default."""
	if value is None:
		return default
	try:
		return int(value)
	except (TypeError, ValueError):
		return default
