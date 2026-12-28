#!/usr/bin/env python3
"""Read-only integrity scan of the stored (seed) questions, plus a random sample sheet for a human reviewer.

Run from the repository root:
    PYTHONPATH=backend .venv/bin/python scripts/verify_stored.py [--sample 100] [--out review.csv] [--seed 1]

Automatic checks (same rules as the runtime validator, plus cross-question checks):
  - every question passes app.validators.question.validate (one answer key in range, no duplicate options, explanations);
  - every leaf key exists in the syllabus;
  - repeated content (same stem, passage and options) is reported as a warning: seeding keeps only the first copy;
These checks find structural defects only. They cannot tell whether a fact is true: that needs a person, which is
what the sample sheet is for. Exit code 1 when any automatic check fails.
"""

import argparse
import collections
import csv
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from app.services.seed import SEED_DIR, load_curated  # noqa: E402
from app.validators.question import validate  # noqa: E402

FILES = [
    ("curated_questions.json", "curated"),
    ("curated_questions_d.json", "curated"),
    ("legacy_generated_questions.json", "legacy"),
]


def load_all():
    out = []
    for name, source in FILES:
        for q in load_curated(name, source):
            out.append((name, q))
    return out


def scan(rows) -> tuple[list[str], list[str]]:
    """Returns (errors, warnings)."""
    leaves = {leaf["key"] for subj in json.loads((SEED_DIR / "syllabus.json").read_text()) for leaf in _leaves(subj)}
    problems: list[str] = []
    by_hash: dict[str, list[str]] = collections.defaultdict(list)
    for name, q in rows:
        where = f"{name} [{q.leaf_key}] {q.stem[:60]!r}"
        problems += [f"{where}: {p}" for p in validate(q)]
        if q.leaf_key not in leaves:
            problems.append(f"{where}: unknown leaf key")
        by_hash[q.content_hash()].append(where)
    warnings = [f"repeated content: {w[0]} (+{len(w) - 1})" for w in by_hash.values() if len(w) > 1]
    return problems, warnings


def _leaves(subject: dict):
    """Yield leaf dicts from a syllabus subject, whatever the nesting depth."""
    stack = [subject]
    while stack:
        node = stack.pop()
        if isinstance(node, dict):
            if "key" in node and "name" in node and "/" in str(node["key"]):
                yield node
            stack.extend(v for v in node.values() if isinstance(v, (dict, list)))
        elif isinstance(node, list):
            stack.extend(node)


def sample_sheet(rows, per_subject: int, seed: int, out: Path) -> int:
    rng = random.Random(seed)
    by_subject: dict[str, list] = collections.defaultdict(list)
    for name, q in rows:
        by_subject[q.leaf_key[0]].append((name, q))
    n = 0
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(
            [
                "subject",
                "file",
                "leaf",
                "stem",
                "passage",
                "options",
                "marked_answer",
                "explanation",
                "verdict",
                "notes",
            ]
        )
        for subj in sorted(by_subject):
            pool = by_subject[subj]
            for name, q in rng.sample(pool, min(per_subject, len(pool))):
                opts = " | ".join(f"{chr(65 + i)}. {o}" for i, o in enumerate(q.options))
                w.writerow(
                    [
                        subj,
                        name,
                        q.leaf_key,
                        q.stem,
                        q.passage or "",
                        opts,
                        chr(65 + q.answer),
                        q.explanations[q.answer],
                        "",
                        "",
                    ]
                )
                n += 1
    return n


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", type=int, default=100, help="questions per subject in the review sheet")
    ap.add_argument("--out", type=Path, default=None, help="write the review sheet (CSV) here")
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    rows = load_all()
    problems, warnings = scan(rows)
    print(f"{len(rows)} stored questions scanned: {len(problems)} error(s), {len(warnings)} warning(s)")
    for p in problems[:50]:
        print("  ERROR", p)
    for w in warnings[:50]:
        print("  warn ", w)
    if a.out:
        print(f"review sheet: {sample_sheet(rows, a.sample, a.seed, a.out)} rows -> {a.out}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
