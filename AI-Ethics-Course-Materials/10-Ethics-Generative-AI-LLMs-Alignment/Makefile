PYTHON ?= python3

.PHONY: setup notebook report render check clean

setup:
	$(PYTHON) -m pip install -r code/requirements.txt

notebook:
	bash scripts/run_notebook.sh

report:
	bash scripts/build_report.sh

render:
	bash scripts/render_pdf.sh

check:
	bash scripts/check_repo.sh

clean:
	rm -f report/*.aux report/*.bbl report/*.blg report/*.fdb_latexmk report/*.fls report/*.log report/*.out report/*.toc report/*.synctex.gz
	rm -rf tmp/pdfs
