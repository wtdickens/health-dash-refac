"""Data validation entry point for imported/prepared datasets."""

from __future__ import annotations

from pathlib import Path


def validate_data(path: str = "data") -> int:
	"""Return 0 when the data directory exists; non-zero otherwise."""
	data_dir = Path(path)
	if not data_dir.exists():
		print(f"[validate_data] path not found: {path}")
		return 1

	print(f"[validate_data] path exists: {path}")
	return 0


if __name__ == "__main__":
	raise SystemExit(validate_data())
