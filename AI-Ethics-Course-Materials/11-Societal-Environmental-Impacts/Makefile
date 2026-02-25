PYTHON ?= python3

.PHONY: setup artifacts report check all clean

setup:
	$(PYTHON) -m pip install -r code/requirements.txt

artifacts:
	$(PYTHON) code/generate_artifacts.py

report:
	bash scripts/build_report.sh

check:
	bash scripts/check_repo.sh

all: artifacts report check

clean:
	rm -f report/*.aux report/*.bbl report/*.blg report/*.fdb_latexmk report/*.fls report/*.log report/*.out report/*.toc report/*.lof report/*.lot report/*.synctex.gz
	rm -rf tmp/pdfs
