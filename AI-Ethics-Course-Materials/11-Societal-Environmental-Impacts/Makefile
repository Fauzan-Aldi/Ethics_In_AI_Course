PYTHON ?= python3
VENV_DIR ?= .venv
VENV_PY := $(VENV_DIR)/bin/python3

.PHONY: setup artifacts report check all clean

setup:
	$(PYTHON) -m venv $(VENV_DIR)
	$(VENV_PY) -m pip install --upgrade pip
	$(VENV_PY) -m pip install -r code/requirements.txt

artifacts:
	$(VENV_PY) code/generate_artifacts.py

report:
	bash scripts/build_report.sh

check:
	bash scripts/check_repo.sh

all: artifacts report check

clean:
	rm -f report/*.aux report/*.bbl report/*.blg report/*.fdb_latexmk report/*.fls report/*.log report/*.out report/*.toc report/*.lof report/*.lot report/*.synctex.gz
	rm -rf tmp/pdfs
