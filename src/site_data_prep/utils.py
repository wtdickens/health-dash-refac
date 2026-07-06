"""Common helpers for dashboard data preparation scripts."""

from __future__ import annotations

import json
from pathlib import Path


def aggregate_numeric(
	rows: list[dict[str, object]],
	group_key: str,
	value_key: str,
) -> dict[str, float]:
	"""Aggregate a numeric value by grouping key."""
	grouped: dict[str, float] = {}
	for row in rows:
		group = str(row.get(group_key, "unknown"))
		value = float(row.get(value_key, 0) or 0)
		grouped[group] = grouped.get(group, 0.0) + value
	return grouped


def write_json(path: str | Path, payload: dict[str, object]) -> None:
	"""Write json to disk with deterministic formatting."""
	output = Path(path)
	output.parent.mkdir(parents=True, exist_ok=True)
	output.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
