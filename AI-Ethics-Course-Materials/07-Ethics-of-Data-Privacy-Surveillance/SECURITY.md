# Security Policy

## Reporting

If you find a security issue in project tooling or artifacts, report it privately to the project maintainer.

## Supported Surface

This project is educational and uses synthetic data. Security considerations primarily apply to:

- script execution (`scripts/`)
- artifact integrity (`report/evidence/manifest.*`)
- dependency usage in notebooks

## Security Expectations

- Do not commit secrets, API tokens, or personal data.
- Keep notebook outputs free of sensitive identifiers.
- Recompute integrity manifest after evidence changes.
