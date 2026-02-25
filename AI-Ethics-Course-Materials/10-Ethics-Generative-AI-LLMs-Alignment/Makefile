PYTHON ?= python3

.PHONY: setup check report clean

setup:
	$(PYTHON) -m pip install -r code/requirements.txt

check:
	bash scripts/check_repo.sh

report:
	bash scripts/build_report.sh

clean:
	rm -f report/*.aux report/*.bbl report/*.blg report/*.fdb_latexmk report/*.fls report/*.log report/*.out report/*.toc report/*.synctex.gz
	rm -rf tmp/pdfs
