# Contributing

Thanks for your interest in improving this project.

## Scope
This repository is a course project with a reproducible notebook pipeline and an IEEE-style report. Contributions should focus on:
- Improving reproducibility and clarity
- Extending analysis in a documented, testable way
- Fixing errors in figures, tables, or report text

## Workflow
1. Open an issue describing the change.
2. Create a branch and make changes.
3. Run the checks:

```bash
make check
```

4. If you changed the notebook, regenerate outputs:

```bash
make notebook
make report
```

## Style
- Keep outputs deterministic (set seeds, avoid nondeterministic sampling without controls).
- Prefer small, auditable changes.
- Use ASCII hyphens only in LaTeX files.

## License
By contributing, you agree that your work will be released under the MIT License.
