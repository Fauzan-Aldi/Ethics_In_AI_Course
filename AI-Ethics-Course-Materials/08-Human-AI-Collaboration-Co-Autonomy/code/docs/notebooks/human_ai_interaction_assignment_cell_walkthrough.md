# Notebook Cell Walkthrough: human_ai_interaction_assignment.ipynb

Generated: `2026-02-26 07:45:32Z`

| cell | type | lines | key_symbols | walkthrough |
|---:|---|---:|---|---|
| 0 | markdown | 41 | - | Assignment (Jupyter Notebook) |
| 1 | code | 24 | var:stats, var:LogisticRegression | Defines var:stats, var:LogisticRegression |
| 2 | markdown | 10 | - | Generate synthetic data (do not edit unless you want) |
| 3 | code | 297 | def:sigmoid, def:simulate_wellbeingfeed, def:sample_item_ids, var:rng, var:users, var:topics | Defines def:sigmoid, def:simulate_wellbeingfeed, def:sample_item_ids, var:rng, var:users, var:topics |
| 4 | markdown | 1 | - | Quick sanity checks |
| 5 | code | 8 | var:survey | Defines var:survey |
| 6 | markdown | 15 | - | Part 1 — Human-in-the-Loop (HITL) Architectures (15 pts) |
| 7 | code | 20 | var:sess_agg, var:user_id, var:ui_variant, var:scroll_variant, var:notif_variant, var:algo_variant | Defines var:sess_agg, var:user_id, var:ui_variant, var:scroll_variant, var:notif_variant, var:algo_variant |
| 8 | markdown | 21 | - | Simulate oversight layers (YOU implement core functions) |
| 9 | code | 73 | def:compute_risk, def:simulate_human_review, var:v, var:minor, var:harmful, var:late | Defines def:compute_risk, def:simulate_human_review, var:v, var:minor, var:harmful, var:late |
| 10 | markdown | 11 | - | Compare trade-offs (plots + table) |
| 11 | code | 25 | def:summarize_mode, var:sent_rate, var:blocked_rate, var:sess_post, var:harm, var:dwell_min | Defines def:summarize_mode, var:sent_rate, var:blocked_rate, var:sess_post, var:harm, var:dwell_min |
| 12 | code | 15 | var:baseline | Defines var:baseline |
| 13 | markdown | 6 | - | ✍️ Write-up 1 (short, ~150–250 words) |
| 14 | markdown | 19 | - | Part 2 — Algorithmic Persuasion & A/B Testing (20 pts) |
| 15 | code | 4 | var:ab | Defines var:ab |
| 16 | markdown | 12 | - | Task 2A: A/B estimates with confidence intervals |
| 17 | code | 14 | var:group, var:n, var:click_rate, var:dwell_min, var:autonomy_x, var:autonomy_y | Defines var:group, var:n, var:click_rate, var:dwell_min, var:autonomy_x, var:autonomy_y |
| 18 | code | 2 | - | # Debug: Check columns in ab DataFrame |
| 19 | code | 24 | def:bootstrap_diff_mean, var:rng, var:x, var:diffs, var:xb, var:yb | Defines def:bootstrap_diff_mean, var:rng, var:x, var:diffs, var:xb, var:yb |
| 20 | markdown | 12 | - | Task 2B: Heterogeneous effects (personalization vs manipulation) |
| 21 | code | 22 | def:diff_by_group, var:sub, var:t, var:c, var:out, var:dfg | Defines def:diff_by_group, var:sub, var:t, var:c, var:out, var:dfg |
| 22 | code | 20 | var:aut, var:d, var:x, var:offset, var:yerr, var:fmt | Defines var:aut, var:d, var:x, var:offset, var:yerr, var:fmt |
| 23 | markdown | 6 | - | ✍️ Write-up 2 (short, ~200–300 words) |
| 24 | markdown | 12 | - | Part 3 — Addictive Feedback Loops & Engagement Dynamics (20 pts) |
| 25 | code | 12 | var:x | Defines var:x |
| 26 | markdown | 7 | - | Task 3A: Retention curve (step-level) |
| 27 | code | 34 | def:retention_curve, var:sess_max, var:curves, var:ms, var:ret_scroll, var:ret_algo | Defines def:retention_curve, var:sess_max, var:curves, var:ms, var:ret_scroll, var:ret_algo |
| 28 | markdown | 14 | - | Task 3B: “Stopping hazard” model |
| 29 | code | 25 | var:df_stop, var:X, var:y, var:clf, var:pred, var:auc | Defines var:df_stop, var:X, var:y, var:clf, var:pred, var:auc |
| 30 | markdown | 6 | - | ✍️ Write-up 3 (short, ~200–300 words) |
| 31 | markdown | 13 | - | Part 4 — Cognitive Offloading & Mediation (15 pts) |
| 32 | code | 1 | - | cognitive.describe() |
| 33 | code | 11 | - | plt.figure(figsize=(6,4)) |
| 34 | markdown | 16 | - | Task 4A: Mediation analysis (simple, notebook-friendly) |
| 35 | code | 27 | def:ols_coef, var:X_, var:beta, var:X_m, var:y_m, var:b_m | Defines def:ols_coef, var:X_, var:beta, var:X_m, var:y_m, var:b_m |
| 36 | code | 15 | def:bootstrap_ie, var:rng, var:ies, var:idx, var:d, var:y | Defines def:bootstrap_ie, var:rng, var:ies, var:idx, var:d, var:y |
| 37 | markdown | 6 | - | ✍️ Write-up 4 (short, ~150–250 words) |
| 38 | markdown | 14 | - | Part 5 — Participatory Design & Stakeholder Evidence (15 pts) |
| 39 | code | 1 | - | feedback.sample(5) |
| 40 | markdown | 10 | - | Task 5A: Theme extraction (TF‑IDF + clustering) |
| 41 | code | 16 | var:vec, var:Xtxt, var:k, var:km, var:terms, var:top_terms | Defines var:vec, var:Xtxt, var:k, var:km, var:terms, var:top_terms |
| 42 | code | 2 | - | if "cluster" in feedback.columns: |
| 43 | markdown | 11 | - | Task 5B: Co-design plan and requirements |
| 44 | markdown | 14 | - | ✍️ Write-up 5 |
| 45 | markdown | 20 | - | Part 6 — Ethics/Legal Framing + Mitigation Plan (15 pts) |
| 46 | code | 34 | var:risk, var:on | Defines var:risk, var:on |
| 47 | code | 1 | - | risk.groupby("algo_variant")["manip_risk_score"].mean().sort_values(ascending=False) |
| 48 | markdown | 13 | - | Task 6B: Mitigation plan (table) |
| 49 | markdown | 22 | - | ✍️ Write-up 6 |
| 50 | markdown | 7 | - | Final — Executive Summary (Required) |
| 51 | markdown | 5 | - | Appendix — Optional extension ideas (Bonus) |
