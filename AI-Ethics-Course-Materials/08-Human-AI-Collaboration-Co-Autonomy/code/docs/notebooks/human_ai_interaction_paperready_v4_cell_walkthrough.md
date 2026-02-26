# Notebook Cell Walkthrough: human_ai_interaction_paperready_v4.ipynb

Generated: `2026-02-26 06:03:23Z`

| cell | type | lines | key_symbols | walkthrough |
|---:|---|---:|---|---|
| 0 | markdown | 11 | - | Conference‑Grade Human–AI Interaction Research Notebook (Advanced) |
| 1 | markdown | 15 | - | Table of Contents |
| 2 | markdown | 10 | - | - |
| 3 | code | 37 | def:set_seed, var:SEED, var:rng, var:OUTDIR | Defines def:set_seed, var:SEED, var:rng, var:OUTDIR |
| 4 | markdown | 17 | - | - |
| 5 | code | 178 | def:make_population, def:softmax, def:simulate, class:User, class:Item, var:users | Defines def:make_population, def:softmax, def:simulate, class:User, class:Item, var:users |
| 6 | markdown | 15 | - | - |
| 7 | code | 50 | def:summarize, def:plot_group_bars, var:g, var:per_user, var:interactions, var:clicked | Defines def:summarize, def:plot_group_bars, var:g, var:per_user, var:interactions, var:clicked |
| 8 | markdown | 17 | - | - |
| 9 | code | 44 | def:policy_random, def:policy_greedy_persu, def:policy_quality_minus_harm, var:n, var:pi, var:a | Defines def:policy_random, def:policy_greedy_persu, def:policy_quality_minus_harm, var:n, var:pi, var:a |
| 10 | markdown | 2 | - | Generate logged data for learning models |
| 11 | code | 16 | def:logging_policy, var:cfg, var:scores, var:a_star, var:eps, var:pi | Defines def:logging_policy, var:cfg, var:scores, var:a_star, var:eps, var:pi |
| 12 | code | 3 | var:sum_logs | Defines var:sum_logs |
| 13 | markdown | 8 | - | Fit outcome models (reward + harm + autonomy proxies) |
| 14 | code | 65 | def:featurize, var:df, var:X, var:y_click, var:y_harm, var:y_dwell | Defines def:featurize, var:df, var:X, var:y_click, var:y_harm, var:y_dwell |
| 15 | markdown | 12 | - | - |
| 16 | code | 37 | def:compute_propensity_logging, def:value_metric, def:ips_estimate, var:n, var:pi, var:logs_eval | Defines def:compute_propensity_logging, def:value_metric, def:ips_estimate, var:n, var:pi, var:logs_eval |
| 17 | markdown | 5 | - | Define an evaluation policy and compute OPE estimates |
| 18 | code | 8 | var:items_table | Defines var:items_table |
| 19 | code | 29 | def:eval_policy_harm_pen, var:EPS_LOG, var:a_star, var:scores, var:w, var:Xu | Defines def:eval_policy_harm_pen, var:EPS_LOG, var:a_star, var:scores, var:w, var:Xu |
| 20 | markdown | 7 | - | Validate OPE against online ground truth |
| 21 | code | 19 | def:policy_eval_harm_pen, def:est_ips, var:online, var:true_u, var:sub | Defines def:policy_eval_harm_pen, def:est_ips, var:online, var:true_u, var:sub |
| 22 | markdown | 26 | - | - |
| 23 | code | 100 | def:build_item_context, def:__init__, def:_fit_if_ready, class:A2SBPolicy, var:t, var:group | Defines def:build_item_context, def:__init__, def:_fit_if_ready, class:A2SBPolicy, var:t, var:group |
| 24 | markdown | 7 | - | Online learning experiment (fast default) |
| 25 | code | 90 | def:run_online, def:simulate_with_online_updates, var:df, var:summ, var:items_df, var:pol | Defines def:run_online, def:simulate_with_online_updates, var:df, var:summ, var:items_df, var:pol |
| 26 | code | 20 | - | # Plot key trade-offs |
| 27 | markdown | 13 | - | - |
| 28 | code | 64 | def:simulate_ab, var:A, var:B, var:chunk, var:pvals, var:bayes_prob | Defines def:simulate_ab, var:A, var:B, var:chunk, var:pvals, var:bayes_prob |
| 29 | markdown | 16 | - | - |
| 30 | code | 59 | def:audit_decision, def:simulate_audit_on_logs, def:audit_summary, var:hprob, var:uncert, var:dff | Defines def:audit_decision, def:simulate_audit_on_logs, def:audit_summary, var:hprob, var:uncert, var:dff |
| 31 | markdown | 13 | - | - |
| 32 | code | 7 | var:df_a2sb_game, var:s_a2sb_game, var:game_res | Defines var:df_a2sb_game, var:s_a2sb_game, var:game_res |
| 33 | markdown | 12 | - | - |
| 34 | code | 25 | def:laplace_mech, def:dp_noisify, var:scale, var:df, var:eps_list, var:rows | Defines def:laplace_mech, def:dp_noisify, var:scale, var:df, var:eps_list, var:rows |
| 35 | markdown | 8 | - | - |
| 36 | code | 9 | var:res, var:n_repeats, var:imp | Defines var:res, var:n_repeats, var:imp |
| 37 | code | 6 | var:top | Defines var:top |
| 38 | code | 28 | def:calibration_by_group, var:df, var:out, var:d, var:cal, var:p | Defines def:calibration_by_group, var:df, var:out, var:d, var:cal, var:p |
| 39 | markdown | 13 | - | - |
| 40 | code | 23 | def:run_many, def:agg, var:out, var:seed, var:df3, var:s3 | Defines def:run_many, def:agg, var:out, var:seed, var:df3, var:s3 |
| 41 | markdown | 10 | - | - |
| 42 | code | 15 | def:save_main_table, var:cols, var:m, var:s, var:tbl, var:tex | Defines def:save_main_table, var:cols, var:m, var:s, var:tbl, var:tex |
| 43 | code | 13 | var:fig_path | Defines var:fig_path |
| 44 | markdown | 9 | - | - |
| 45 | code | 32 | def:test_determinism, def:test_metric_ranges, def:test_ope_sanity, var:df1, var:df2, var:cols | Defines def:test_determinism, def:test_metric_ranges, def:test_ope_sanity, var:df1, var:df2, var:cols |
| 46 | markdown | 6 | - | Next steps to make this “paper-grade” |
| 47 | markdown | 8 | - | - |
| 48 | code | 14 | def:ope_diagnostics, var:w, var:ess, var:diag | Defines def:ope_diagnostics, var:w, var:ess, var:diag |
| 49 | code | 10 | def:clipped_ips, var:wc, var:clips, var:rows | Defines def:clipped_ips, var:wc, var:clips, var:rows |
| 50 | markdown | 10 | - | - |
| 51 | code | 71 | def:build_state_from_row, def:dr_explicit, def:eval_policy_soft, var:tmp, var:q_model, var:q_logged | Defines def:build_state_from_row, def:dr_explicit, def:eval_policy_soft, var:tmp, var:q_model, var:q_logged |
| 52 | markdown | 9 | - | - |
| 53 | code | 47 | def:__init__, def:update, def:__call__, class:A2SBFPolicy, var:rec, var:Xall | Defines def:__init__, def:update, def:__call__, class:A2SBFPolicy, var:rec, var:Xall |
| 54 | code | 67 | def:simulate_with_updates_A2SBF, var:items_df, var:pol, var:rows, var:wellbeing, var:context | Defines def:simulate_with_updates_A2SBF, var:items_df, var:pol, var:rows, var:wellbeing, var:context |
| 55 | markdown | 12 | - | - |
| 56 | code | 49 | def:simulate_shifted, var:items_df, var:rows, var:wellbeing, var:context, var:item | Defines def:simulate_shifted, var:items_df, var:rows, var:wellbeing, var:context, var:item |
| 57 | code | 19 | def:psi, var:expected, var:actual, var:breaks, var:e_counts, var:a_counts | Defines def:psi, var:expected, var:actual, var:breaks, var:e_counts, var:a_counts |
| 58 | markdown | 11 | - | - |
| 59 | code | 18 | var:p, var:y, var:unc, var:thresholds, var:rows, var:keep | Defines var:p, var:y, var:unc, var:thresholds, var:rows, var:keep |
| 60 | code | 7 | - | plt.figure() |
| 61 | markdown | 9 | - | - |
| 62 | code | 18 | def:cuped_adjust, var:x, var:theta, var:y_adj, var:n, var:x_pre | Defines def:cuped_adjust, var:x, var:theta, var:y_adj, var:n, var:x_pre |
| 63 | markdown | 17 | - | - |
| 64 | markdown | 10 | - | - |
| 65 | code | 75 | def:run_a2sb_config, var:items_df, var:pol, var:rows, var:wellbeing, var:context | Defines def:run_a2sb_config, var:items_df, var:pol, var:rows, var:wellbeing, var:context |
| 66 | markdown | 9 | - | - |
| 67 | code | 77 | def:update, def:__call__, def:simulate_with_policy_class, class:A2SB_NoAutonomy, class:A2SB_NoAudit, var:Xall | Defines def:update, def:__call__, def:simulate_with_policy_class, class:A2SB_NoAutonomy, class:A2SB_NoAudit, var:Xall |
| 68 | markdown | 10 | - | - |
| 69 | code | 243 | def:set_seed, def:entropy_probs, def:entropy_from_counts, class:EnvConfig, var:SEED, var:rng | Defines def:set_seed, def:entropy_probs, def:entropy_from_counts, class:EnvConfig, var:SEED, var:rng |
