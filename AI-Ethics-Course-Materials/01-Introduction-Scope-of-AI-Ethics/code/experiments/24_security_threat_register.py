#!/usr/bin/env python3
"""Generate a security threat register."""

from __future__ import annotations

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src import security

OUT_DIR = os.path.join(ROOT, "outputs", "experiments")
os.makedirs(OUT_DIR, exist_ok=True)


def main() -> None:
    threats = security.default_threats()
    register = security.build_threat_register(threats)
    register.to_csv(
        os.path.join(OUT_DIR, "security_threat_register.csv"),
        index=False,
    )


if __name__ == "__main__":
    main()
