from src.site_data_prep.aggregate_by_state import aggregate_by_state


def test_aggregate_by_state_sums_population() -> None:
	rows = [
		{"state": "CA", "population": 100},
		{"state": "CA", "population": 50},
		{"state": "NY", "population": 25},
	]
	assert aggregate_by_state(rows) == {"CA": 150.0, "NY": 25.0}
