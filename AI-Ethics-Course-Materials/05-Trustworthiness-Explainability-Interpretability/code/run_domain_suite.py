from __future__ import annotations

import os

import numpy as np
import pandas as pd

from domain_datasets import list_domains, load_domain_dataset
from xai_toolkit import (
    SEED,
    attribution_stability,
    bootstrap_attributions,
    deletion_insertion_curve,
    eval_clf,
    faithfulness_auc,
    lime_local_surrogate,
    mc_shapley,
    seed_everything,
    train_logreg,
    train_rf,
)


def run_domain_suite(domains=None, seed: int = SEED) -> pd.DataFrame:
    seed_everything(seed)
    domains = domains or list_domains()
    rows = []
    for domain in domains:
        ds = load_domain_dataset(domain, seed=seed)
        dataset = ds.bundle
        for make_model in [train_logreg, train_rf]:
            mb = make_model(dataset)
            mb.fit_fn(dataset.X_train, dataset.y_train)
            proba = mb.predict_proba_fn(dataset.X_test)
            metrics = eval_clf(dataset.y_test, proba)

            bg = dataset.X_train[
                np.random.choice(len(dataset.X_train), size=min(400, len(dataset.X_train)), replace=False)
            ]
            rng = np.random.default_rng(seed)
            idxs = rng.choice(len(dataset.X_test), size=min(8, len(dataset.X_test)), replace=False)

            explainers = {
                "lime": lambda x: lime_local_surrogate(
                    mb.predict_proba_fn, x, bg, num_samples=1200, kernel_width=2.0, ridge_alpha=1.0, seed=seed
                ),
                "mcshap": lambda x: mc_shapley(
                    mb.predict_proba_fn, x, bg, num_permutations=180, seed=seed
                ),
            }

            for ex_name, ex_fn in explainers.items():
                del_aucs = []
                ins_aucs = []
                stabs = []
                for i, idx in enumerate(idxs):
                    x0 = dataset.X_test[idx]
                    a = ex_fn(x0)
                    fr, pred_del = deletion_insertion_curve(mb.predict_proba_fn, x0, a, bg, steps=15, mode="deletion")
                    fr, pred_ins = deletion_insertion_curve(mb.predict_proba_fn, x0, a, bg, steps=15, mode="insertion")
                    del_aucs.append(faithfulness_auc(fr, pred_del))
                    ins_aucs.append(faithfulness_auc(fr, pred_ins))

                    if i == 0:
                        attrs, mean = bootstrap_attributions(
                            lambda x, b: ex_fn(x), x0, bg, B=10, frac_bg=0.7, seed=seed
                        )
                        sims = [attribution_stability(mean, attrs[b])["cosine"] for b in range(attrs.shape[0])]
                        stabs.append(float(np.mean(sims)))

                row = {
                    "domain": ds.meta.get("domain", domain),
                    "dataset": dataset.name,
                    "model": mb.name,
                    "explainer": ex_name,
                    **metrics,
                    "del_auc_mean": float(np.mean(del_aucs)),
                    "ins_auc_mean": float(np.mean(ins_aucs)),
                    "stab_cos_boot_mean": float(np.mean(stabs)) if stabs else float("nan"),
                }
                rows.append(row)

    return pd.DataFrame(rows)


if __name__ == "__main__":
    df = run_domain_suite()
    out_dir = os.path.join(os.getcwd(), "outputs")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "domain_suite.csv")
    df.to_csv(out_path, index=False)
    print(df.head(10))
    print(f"\nSaved results to: {out_path}")
