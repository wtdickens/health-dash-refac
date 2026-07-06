"""Aggregate prepared records by income bucket."""

from __future__ import annotations

from .utils import aggregate_numeric


def aggregate_by_income(rows: list[dict[str, object]]) -> dict[str, float]:
	"""Return total population by income bucket."""
	return aggregate_numeric(rows, group_key="income_bucket", value_key="population")
