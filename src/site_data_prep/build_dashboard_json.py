"""Build a dashboard payload from pre-aggregated data."""

from __future__ import annotations

from .aggregate_by_income import aggregate_by_income
from .aggregate_by_state import aggregate_by_state
from .utils import write_json


def build_dashboard_payload(rows: list[dict[str, object]]) -> dict[str, object]:
	"""Create the JSON payload consumed by the site."""
	return {
		"summary": {
			"records": len(rows),
			"total_population": sum(float(r.get("population", 0) or 0) for r in rows),
		},
		"by_state": aggregate_by_state(rows),
		"by_income": aggregate_by_income(rows),
	}


def build_dashboard_json(rows: list[dict[str, object]], output_path: str) -> None:
	"""Build and write dashboard JSON."""
	write_json(output_path, build_dashboard_payload(rows))
