# Quality Gates

This project is considered complete when all gates pass.

## Gate 1: Documentation Hygiene

Command:

```bash
make check-docs
```

Pass criteria:

- No unresolved placeholder markers in canonical docs/artifacts.

## Gate 2: Evidence Integrity

Command:

```bash
make manifest
```

Pass criteria:

- `report/evidence/manifest.json` exists.
- `report/evidence/manifest.sha256` exists and matches files.

## Gate 3: Report Completeness

Command:

```bash
make validate-report
```

Pass criteria:

- Final IEEE PDF has at least 50 pages.
- Required report themes and section coverage are present in `report/ieee/main.tex`.
- Bibliography section exists.

## Gate 4: Structural + Semantic Validation

Command:

```bash
make validate
```

Pass criteria:

- Required folders/files exist.
- JSON files are valid.
- Completed notebooks exist and are placeholder-free.
- Manifest checksums verify.
- Evidence content passes semantic checks.
- Report completeness gate passes.

## Gate 5: Report Build

Command:

```bash
make report-ieee
```

Pass criteria:

- IEEE report compiles successfully.
- Output PDF exists at `report/ieee/output/Accountability_Frameworks_AI_IEEE_Report.pdf`.

## Gate 6: End-to-End Pipeline

Command:

```bash
make build-all
```

Pass criteria:

- All previous gates pass in sequence.
