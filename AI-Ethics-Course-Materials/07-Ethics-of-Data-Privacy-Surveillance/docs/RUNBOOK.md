# Runbook

## 1. Install Dependencies

```bash
pip install -r code/requirements.txt
```

## 2. Build IEEE Report

```bash
make report-ieee
```

## 3. Generate Evidence Integrity Manifest

```bash
make manifest
```

## 4. Validate Repository

```bash
make validate
```

## 4.1 Validate Evidence Semantics Only

```bash
make validate-content
```

## 4.2 Validate Report Completeness Only

```bash
make validate-report
```

## 5. Full End-to-End Build

```bash
make build-all
```

## 5.1 CI Validation (GitHub Actions)

Quality gates are also automated in:

- `.github/workflows/quality.yml`

## 6. Expected Final Outputs

- `report/ieee/output/Accountability_Frameworks_AI_IEEE_Report.pdf`
- `report/evidence/manifest.json`
- `report/evidence/manifest.sha256`
- Report page count >= 20 and section coverage checks pass.
- Zero unresolved placeholders in docs/artifacts.
- Semantic evidence checks pass.
