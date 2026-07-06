"""Aggregate prepared records by state."""

from __future__ import annotations

from .utils import aggregate_numeric


def aggregate_by_state(rows: list[dict[str, object]]) -> dict[str, float]:
	"""Return total population by state."""
	return aggregate_numeric(rows, group_key="state", value_key="population")
