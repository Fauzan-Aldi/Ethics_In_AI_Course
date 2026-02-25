PYTHON ?= python3

.PHONY: setup pipeline report check clean

setup:
	$(PYTHON) -m pip install -r code/requirements.txt

pipeline:
	bash scripts/run_pipeline.sh

report:
	bash scripts/build_report.sh

check:
	bash scripts/check_repo.sh

clean:
	rm -f report/*.aux report/*.bbl report/*.blg report/*.fdb_latexmk report/*.fls report/*.log report/*.out report/*.toc report/*.synctex.gz
	rm -f report/archive/legacy_safety_alignment/adversarial_report_package/*.aux report/archive/legacy_safety_alignment/adversarial_report_package/*.log report/archive/legacy_safety_alignment/adversarial_report_package/*.out report/archive/legacy_safety_alignment/adversarial_report_package/*.toc
	rm -f tmp/pdfs/*.png
