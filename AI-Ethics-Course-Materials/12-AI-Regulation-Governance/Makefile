PYTHON ?= python3

.PHONY: setup pipeline report check clean

setup:
	@set -e; \
	PY_EXEC=""; \
	for py in "$(PYTHON)" python3 /Library/Frameworks/Python.framework/Versions/3.10/bin/python3; do \
	  if command -v $$py >/dev/null 2>&1 || [ -x "$$py" ]; then \
	    if $$py - <<'PY' >/dev/null 2>&1; then \
import numpy, pandas, matplotlib, seaborn  # noqa: F401 \
PY \
	      PY_EXEC=$$py; \
	      break; \
	    fi; \
	  fi; \
	done; \
	if [ -n "$$PY_EXEC" ]; then \
	  echo "Dependencies already available in $$PY_EXEC"; \
	else \
	  $(PYTHON) -m pip install -r code/requirements.txt; \
	fi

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
