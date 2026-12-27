#!/usr/bin/env python3
"""Builds backend/app/resources/seed/curated_questions_d.json from the hand-written sources in scripts/content/d*.py.

Each source line is  Q(leaf_name, difficulty, stem, correct, [three wrong options], ref, why=None).
The builder only checks structure (leaf exists, 4 distinct options, a reference is given, no duplicate stems); it cannot check facts.
Facts are checked by people and sources: see docs/CONTENT-SOURCES.md.

Run from the repository root:  python3 scripts/build_curated_d.py
"""

import importlib
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "content"))
SEED = ROOT / "backend/app/resources/seed"
PARTS = [
    "d1_principles_legislative",
    "d1_executive_judicial_commissions",
    "d1_topups",
    "d1_bill_of_rights",
    "d1_other_articles",
]

syllabus = json.loads((SEED / "syllabus.json").read_text())
LEAVES = {lf["key"]: lf for s in syllabus for lf in s["leaves"]}
BY_NAME: dict[str, list[str]] = {}
for k in LEAVES:
    if k.startswith("D"):
        BY_NAME.setdefault(k.split("/")[-1], []).append(k)

ROWS: list[tuple] = []


def Q(leaf, d, stem, ok, wrongs, ref, why=None):
    ROWS.append((leaf, d, stem, ok, list(wrongs), ref, why))


def build() -> list[dict]:
    for p in PARTS:
        m = importlib.import_module(p)
        m.add(Q)
    out, seen_stems, errors = [], set(), []
    for i, (leaf, d, stem, ok, wrongs, ref, why) in enumerate(ROWS):
        keys = BY_NAME.get(leaf, [])
        if len(keys) != 1:
            errors.append(f"{leaf!r}: {len(keys)} matching leaves")
            continue
        key = keys[0]
        opts = [ok] + wrongs
        if len(opts) != 4 or len(set(opts)) != 4 or any(not o.strip() for o in opts):
            errors.append(f"{key}: {stem!r}: options must be 4 distinct non-empty strings")
            continue
        if d not in (1, 2, 3):
            errors.append(f"{key}: bad difficulty")
            continue
        if (key, stem) in seen_stems:
            errors.append(f"{key}: duplicate stem {stem!r}")
            continue
        seen_stems.add((key, stem))
        rng = random.Random(f"{key}|{stem}")
        order = list(range(4))
        rng.shuffle(order)
        options = [opts[j] for j in order]
        answer = order.index(0)
        expl = []
        for j in order:
            if j == 0:
                expl.append(f"Correct. {why + ' ' if why else ''}({ref})")
            else:
                expl.append(f"Not correct. The right answer is “{ok}”. ({ref})")
        out.append(
            {
                "external_id": f"{key}#d{i:04d}",
                "leaf": key,
                "difficulty": d,
                "stem": stem,
                "passage": None,
                "options": options,
                "answer": answer,
                "explanations": expl,
                "concept": LEAVES[key]["name"],
                "tip": f"{ref}: {ok}" if len(ok) < 90 else ref,
                "extra": {"ref": ref},
            }
        )
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    return out


if __name__ == "__main__":
    data = build()
    (SEED / "curated_questions_d.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    per = {}
    for q in data:
        per[q["leaf"]] = per.get(q["leaf"], 0) + 1
    print(f"{len(data)} questions for {len(per)} leaves; min {min(per.values())}, max {max(per.values())}")
