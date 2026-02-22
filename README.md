# AI Ethics

**Instructor:** Hossein Sameti  

This repository contains course materials for **AI Ethics**: readings, deep research reports, and summaries organized by syllabus topic.

## Course Description

This course examines the ethical, social, and policy dimensions of artificial intelligence. Students engage with key philosophical foundations, study contemporary ethical dilemmas in AI design and deployment, and explore governance frameworks and technical solutions for building responsible AI systems. The course integrates theory, technical tools, and case studies from real-world systems (e.g., LLMs, facial recognition, autonomous vehicles).

**Prerequisites:** Artificial Intelligence (40417)

---

## Repository Structure

### Overview

- **`AI-Ethics-Course-Materials/`** — Main folder. Contains the full **AI Ethics Course Deep Research Report** (and its **Executive Summary**) located in the `report/` subfolder, plus one subfolder per syllabus topic with topic-specific readings, code, notebooks, and final reports.
  - Each topic folder generally has this layout:
    ```
    <topic-number>-<topic-name>/
      code/         ← Jupyter notebooks, scripts, and data for assignments
      report/       ← LaTeX sources and compiled PDFs for written reports
      report-assets/← figures and other assets used by the report (if any)
    ```

### Topic Folders (Syllabus Order)

| # | Folder | Syllabus Topic |
|---|--------|----------------|
| 1 | `01-Introduction-Scope-of-AI-Ethics` | Introduction: scope of AI ethics, language/computing/intelligence, AI failures (COMPAS, Tay, LLM hallucinations, reward hacking) |
| 2 | `02-Philosophical-Foundations` | Consequentialism, deontology, virtue ethics; trolley problem; alignment problem |
| 3 | `03-Reasoning-Awareness-Consciousness` | Reasoning in AI, awareness/self-representation, theories of consciousness, moral status under uncertainty |
| 4 | `04-Fairness-and-Bias-in-ML` | Statistical fairness, bias sources and measurement, mitigation, case studies |
| 5 | `05-Trustworthiness-Explainability-Interpretability` | XAI, local vs global interpretability, SHAP, LIME, attention |
| 6 | `06-Accountability-Liability-Auditing` | Auditing ML pipelines, tort law and AI, enforceable accountability |
| 7 | `07-Ethics-of-Data-Privacy-Surveillance` | GDPR, differential privacy, data provenance, facial recognition, surveillance |
| 8 | `08-Human-AI-Collaboration-Co-Autonomy` | Human-in-the-loop, trust calibration, manipulation, addiction by design, participatory AI |
| 9 | `09-Safety-Robustness-Autonomous-Systems` | Specification gaming, value learning, reward hacking, adversarial attacks, autonomous vehicles, LAWS |
| 10 | `10-Ethics-Generative-AI-LLMs-Alignment` | Constitutional AI, misalignment, deepfakes, RLHF, CIRL, outer/inner alignment |
| 11 | `11-Societal-Environmental-Impacts` | Labor, automation, inequality, Global South, environmental costs of AI |
| 12 | `12-AI-Regulation-Governance` | EU AI Act, U.S. AI Bill of Rights, China, OECD, liability, certification |

---

## Building & Clean-up 🛠️

To regenerate the `.pdf` versions of the written reports you need a LaTeX installation (e.g. TeX Live, MacTeX, MikTeX).
From the repository root run:
```sh
# compile all top‑level .tex documents
grep -R -l '\\documentclass' AI-Ethics-Course-Materials | \
  while IFS= read -r tex; do
    dir=$(dirname "$tex")
    base=$(basename "$tex")
    (cd "$dir" && pdflatex -interaction=nonstopmode "$base" > /dev/null 2>&1 && \
        pdflatex -interaction=nonstopmode "$base" > /dev/null 2>&1)
  done
```

Auxiliary files (`.aux`, `.log`, `.toc`, …) are ignored by `.gitignore`; to remove them manually use:
```sh
find . -type f \( -name "*.aux" -o -name "*.log" -o -name "*.out" \
            -o -name "*.toc" -o -name "*.synctex.gz" \) -delete
```

Other archives (`*.zip`) included for distribution can be deleted or recreated as needed; they are also ignored in `.gitignore`.

---

## Evaluation

| Component | Weight |
|-----------|--------|
| Homeworks (written and programming) | 20% |
| Quizzes | 20% |
| Course Project | 25% |
| Final Exam | 35% |

---

## Contributing 🤝

This repository is structured for use in a course but may also serve as a reference library. To improve it:

1. **Fork** the repository (or clone directly if you have access).
2. Create a branch named `topic-<number>-<short-description>`.
3. Add new notebooks, reports, or update existing material. Keep each topic folder self-contained.
4. Update the README if you add new folders or subcomponents.
5. Submit a pull request; include a short description and mark any LaTeX compilations that are required.
6. Issues may be opened for typos, missing references, or build problems.

Please observe standard academic integrity and cite sources when adding new material.

---

## License

Unless otherwise noted within individual files, the course materials in this repository are made available under the **MIT License**. Feel free to reuse and adapt content for non‑commercial educational purposes; see `LICENSE` for details.

---

## Key References

- Coeckelbergh, M. (2020). *AI ethics*. MIT Press.
- Dignum, V. (2019). *Responsible artificial intelligence*. Springer.
- D'Ignazio, C., & Klein, L. F. (2020). *Data feminism*. MIT Press.
- Floridi, L. (Ed.). (2023). *The Oxford handbook of ethics of AI*. Oxford University Press.
- European Union. (2024). *Artificial Intelligence Act*. Official Journal of the European Union.
- OECD. (2019). *OECD principles on artificial intelligence*. OECD Publishing.
- UNESCO. (2021). *Recommendation on the ethics of artificial intelligence*. UNESCO.

Further references (e.g. Ngo et al. on alignment, Krakovna et al. on specification gaming, Bai et al. on Constitutional AI, Chalmers on consciousness) are listed in the course syllabus.
