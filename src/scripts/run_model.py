"""Entry point for running the modeling pipeline."""

from __future__ import annotations

import argparse


def run_model(scenario: str, dry_run: bool = False) -> int:
	"""Run model for a scenario; returns process exit code."""
	mode = "dry-run" if dry_run else "execute"
	print(f"[run_model] mode={mode} scenario={scenario}")
	return 0


def parse_args() -> argparse.Namespace:
	parser = argparse.ArgumentParser(description="Run health coverage model.")
	parser.add_argument("--scenario", default="baseline", help="Scenario name from config/")
	parser.add_argument("--dry-run", action="store_true", help="Validate flow without heavy compute")
	return parser.parse_args()


if __name__ == "__main__":
	args = parse_args()
	raise SystemExit(run_model(scenario=args.scenario, dry_run=args.dry_run))
