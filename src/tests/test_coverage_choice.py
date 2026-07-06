from src.site_data_prep.build_dashboard_json import build_dashboard_payload


def test_build_dashboard_payload_contains_expected_sections() -> None:
	rows = [
		{"state": "CA", "income_bucket": "0-138", "population": 100},
		{"state": "NY", "income_bucket": "139-250", "population": 200},
	]
	payload = build_dashboard_payload(rows)

	assert "summary" in payload
	assert "by_state" in payload
	assert "by_income" in payload
	assert payload["summary"]["records"] == 2
