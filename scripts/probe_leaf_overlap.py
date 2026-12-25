#!/usr/bin/env python3
"""Read-only: find leaf pairs whose generators emit identical questions (audit finding F1/T2). Not used at runtime.

Run from the repository root:  PYTHONPATH=backend .venv/bin/python scripts/probe_leaf_overlap.py [--draws 150] [--max-share 0.10]
Exit code 1 if any pair shares more than --max-share of the smaller question set (excluding the allowed pairs below).
"""
import argparse
import collections
import itertools
import os
import random
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("CSC_DATA_DIR", tempfile.mkdtemp(prefix="csc-overlap-"))
sys.path.insert(0, str(ROOT / "backend"))

from app.generators import analytical, numerical, registry, verbal  # noqa: E402



def hashes(gen, key: str, draws: int) -> set[str]:
    out = set()
    for d in (1, 2, 3):
        rng = random.Random(1000 + d)
        for _ in range(draws):
            try:
                out.add(gen.generate(key, d, rng).content_hash())
            except Exception:
                pass
    return out


def pairs(draws: int):
    numerical.register_all(); analytical.register_all(); verbal.register_all()
    sets = {}
    for key in registry.registered():
        sets[key] = hashes(registry.get(key), key, draws)
    for a, b in itertools.combinations(sorted(sets), 2):
        inter = len(sets[a] & sets[b])
        if inter:
            yield a, b, inter, len(sets[a]), len(sets[b])


def main(draws: int, max_share: float) -> int:
    bad = 0
    for a, b, inter, na, nb in pairs(draws):
        share = inter / min(na, nb)
        flag = share > max_share and not (a.startswith("A6/") and b.startswith("A6/"))
        bad += flag
        print(f"{'BAD ' if flag else 'ok  '}{share:5.2f} {inter:4d}  {a}  <->  {b}")
    print(f"pairs over {max_share:.0%}: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--draws", type=int, default=150)
    ap.add_argument("--max-share", type=float, default=0.10)
    a = ap.parse_args()
    sys.exit(main(a.draws, a.max_share))
