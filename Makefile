VENV := venv
PYTHON := $(VENV)/bin/python
PIP := $(VENV)/bin/pip

.PHONY: help venv install run debug clean fclean lint lint-strict

help:
	@echo "Available commands:"
	@echo "  venv         - Create virtual environment"
	@echo "  activate       - source venv/bin/activate"
	@echo "  install      - Install dependencies"
	@echo "  run          - Run the amazing script"
	@echo "  debug        - Run the script with pdb debugger"
	@echo "  clean        - Remove cache and temporary files"
	@echo "  lint         - Run flake8 and mypy (required flags)"
	@echo "  lint-strict  - Run flake8 and mypy in strict mode"

venv:
# 	python3 -m venv $(VENV)
	[ -d $(VENV) ] || python3 -m venv $(VENV)
	$(PIP) install --upgrade pip

install:
	$(PIP) install -e ".[dev]"

run:
	$(PYTHON) a_maze_ing.py config.txt

debug:
	$(PYTHON) -m pdb a_maze_ing.py config.txt

clean:
	rm -rf __pycache__/ .mypy_cache/ .pytest_cache/
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete

fclean: clean
	rm -rf $(VENV)

lint:
	python3 -m flake8 . --exclude=venv,.venv,env,__pycache__,build,dist
	python3 -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	python3 -m flake8 . --exclude=venv,.venv,env,__pycache__,build,dist
	python3 -m mypy . --strict --exclude 'venv|\.venv|env'