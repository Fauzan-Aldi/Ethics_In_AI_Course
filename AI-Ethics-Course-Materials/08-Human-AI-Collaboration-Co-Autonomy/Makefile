SHELL := /bin/bash

.PHONY: all notebook report check clean code_artifacts code_check

all: notebook report check

notebook:
	bash scripts/execute_canonical_notebook.sh
	bash scripts/build_code_artifacts.sh

code_artifacts:
	bash scripts/build_code_artifacts.sh

report:
	bash scripts/build_ieee_report.sh

check:
	bash scripts/check_structure.sh
	bash scripts/check_duplicates.sh
	bash scripts/check_manifest_consistency.sh
	bash scripts/check_pdf_render.sh
	bash scripts/check_code_contracts.sh

code_check:
	bash scripts/check_code_contracts.sh

clean:
	latexmk -C -output-directory=report/canonical/ieee_human_ai/build report/canonical/ieee_human_ai/main.tex || true
	rm -f report/canonical/ieee_human_ai/output/human_ai_interaction_ieee.pdf
	rm -f tmp/pdfs/human_ai_interaction_ieee_page-*.png
