.PHONY: test
test:
	uv run --no-sync python -m unittest tests/test_repository_standard.py -v
	uv run --no-sync python -m compileall -q src tests
