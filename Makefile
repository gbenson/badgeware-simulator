.PHONY: check lint test

check: test

lint:
	flake8
	mypy src tests

test: lint
	pytest -v
