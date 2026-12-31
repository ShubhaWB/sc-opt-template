.PHONY: format lint type test check clean

format:
	@set -e; uv run ruff format .

lint:
	@set -e; uv run --locked ruff check .
	uv run --locked ruff format --check .

type:
	@set -e; uv run --locked mypy


test:
	@set -e; uv run --locked pytest


check: lint type test

clean:
	@rm -rf .pytest_cache .mypy_cache .ruff_cache
	@find . -type d -name "__pycache__" -prune -exec rm -rf {} +
