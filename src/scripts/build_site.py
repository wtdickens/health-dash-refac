"""Entry point for building static site artifacts."""

from __future__ import annotations

from pathlib import Path


def build_site(site_code_dir: str = "src/site_code") -> int:
	"""Validate that site source exists before build tooling is hooked up."""
	site_path = Path(site_code_dir)
	if not site_path.exists():
		print(f"[build_site] missing site directory: {site_code_dir}")
		return 1

	print(f"[build_site] ready: {site_code_dir}")
	return 0


if __name__ == "__main__":
	raise SystemExit(build_site())
