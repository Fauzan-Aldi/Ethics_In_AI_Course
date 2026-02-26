# Repository Architecture

## Design Principles

1. Canonical evidence in one place: `report/evidence/`.
2. Separation of concerns:
   - `code/`: development and experimentation
   - `answers/`: submission-ready copies
   - `report/`: publication + evidence + archives
3. Reproducibility first: scripted validation and manifest integrity checks.
4. Preserve history: legacy reports kept under archive instead of deletion.

## Data and Artifact Flow

1. Notebook development in `code/`.
2. Evidence artifacts consolidated in `report/evidence/`.
3. Integrity metadata generated via `scripts/generate_evidence_manifest.sh`.
4. IEEE report compiled from `report/ieee/main.tex` using figures and evidence summaries.
5. Submission copies maintained in `answers/`.

## Validation Pipeline

- Structural checks: required paths, file presence.
- Syntax checks: JSON validity.
- Content checks: placeholder scan and semantic evidence validation.
- Report completeness checks: minimum page count and required section themes.
- Integrity checks: SHA-256 manifest verification.
- Build checks: IEEE PDF compilation.

## Reliability Notes

- Manifest generation and validation should run sequentially.
- Do not run `make manifest` and `make validate` in parallel to avoid checksum race conditions.
