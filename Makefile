.PHONY: install optional verify test

install:
	python -m pip install -r requirements.txt

optional:
	python -m pip install -r requirements-optional.txt || true

verify:
	python verify_tools.py

test:
	pytest -q
