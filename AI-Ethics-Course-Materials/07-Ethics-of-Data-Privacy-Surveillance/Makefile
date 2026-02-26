.PHONY: report-ieee report-ieee-clean check-docs manifest validate validate-content validate-report build-all

report-ieee:
	pdflatex -interaction=nonstopmode -halt-on-error -output-directory report/ieee/output report/ieee/main.tex
	pdflatex -interaction=nonstopmode -halt-on-error -output-directory report/ieee/output report/ieee/main.tex
	cp report/ieee/output/main.pdf report/ieee/output/Accountability_Frameworks_AI_IEEE_Report.pdf

report-ieee-clean:
	rm -f report/ieee/output/main.aux report/ieee/output/main.log report/ieee/output/main.out

check-docs:
	rg -n "TODO|TBD" README.md answers/*.md answers/artifacts report/README.md report/evidence report/ieee/README.md code/README.md || true

manifest:
	bash scripts/generate_evidence_manifest.sh

validate:
	bash scripts/validate_project.sh

validate-content:
	python3 scripts/validate_evidence_content.py

validate-report:
	python3 scripts/validate_report_completeness.py

build-all:
	bash scripts/build_all.sh
