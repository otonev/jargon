SCRIPT := jargon.py
VENV := .venv
PYTHON := $(VENV)/bin/python
PIP := $(VENV)/bin/pip
REQUIREMENTS_FILE="requirements.txt"
.PHONY: all install run venv

all: install run

$(VENV):
	@/opt/homebrew/bin/python3.13 -m venv $(VENV)

install: $(VENV)
	@$(PIP) install -q -r $(REQUIREMENTS_FILE)

run:
	@$(PYTHON) $(SCRIPT)