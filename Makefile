# Makefile for Cercalia SDK

.PHONY: help install test lint format build publish clean docs

help:
	@echo "Available commands:"
	@echo "  install   : Install the package and development dependencies"
	@echo "  test      : Run tests using pytest with coverage"
	@echo "  lint      : Run ruff and mypy for code quality checks"
	@echo "  format    : Format code using ruff"
	@echo "  docs      : Generate HTML documentation using pdoc"
	@echo "  build     : Build the source distribution and wheel"
	@echo "  publish   : Upload the package to PyPI (requires TWINE_USERNAME and TWINE_PASSWORD)"
	@echo "  clean     : Remove build artifacts and temporary files"

install:
	pip install -e ".[dev,docs]"

test:
	pytest --cov=cercalia tests/

lint:
	ruff check .
	mypy .

format:
	ruff format .

docs:
	rm -rf docs/
	mkdir docs/
	cp -rf templates/logo.svg docs
	pdoc -o docs/ \
		--template-directory templates/ \
		--logo logo.svg \
		--logo-link https://www.cercalia.com/ \
		cercalia

build:
	python3 -m build

publish: build
	python3 -m twine upload dist/*

clean:
	rm -rf build/ dist/ *.egg-info .coverage .pytest_cache .mypy_cache docs/
	find . -type d -name "__pycache__" -exec rm -rf {} +
