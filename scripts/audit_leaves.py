#!/usr/bin/env python3
"""Read-only audit of all syllabus leaves. Not used at runtime.

Cross-checks the syllabus file, the curated and legacy seed files, a freshly seeded temporary database, and the generator registry,
then probes every registered generator (seeded draws at each difficulty) and writes docs/LEAF-INVENTORY.md.

Run from the repository root:  PYTHONPATH=backend .venv/bin/python scripts/audit_leaves.py [--draws 100] [--no-write]
"""

import argparse
import collections
import json
import os
import random
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("CSC_DATA_DIR", tempfile.mkdtemp(prefix="csc-audit-"))
sys.path.insert(0, str(ROOT / "backend"))

from app.generators import analytical, general, numerical, registry, verbal  # noqa: E402
from app.generators.numerical.helpers import FAMILIES  # noqa: E402
from app.generators.verbal.bank import TABLE  # noqa: E402
from app.services import seed as seed_mod  # noqa: E402
from app.validators.question import validate  # noqa: E402
from sqlalchemy import func, select  # noqa: E402
from sqlalchemy.orm import Session  # noqa: E402

SEED = ROOT / "backend/app/resources/seed"


def qualname(fn) -> str:
    return f"{fn.__module__.replace('app.generators.', '')}.{fn.__name__}"


def main(draws: int, write: bool) -> None:
    syllabus = json.loads((SEED / "syllabus.json").read_text())
    leaves = [dict(lf, subject=s["code"], subject_name=s["name"]) for s in syllabus for lf in s["leaves"]]
    keys = [lf["key"] for lf in leaves]
    assert len(keys) == len(set(keys)), "duplicate leaf keys"

    # seed files, counted by source and difficulty without touching a database
    file_counts: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    unknown_leaf = collections.Counter()
    for name, src in (
        ("curated_questions.json", "curated"),
        ("curated_questions_d.json", "curated"),
        ("legacy_generated_questions.json", "legacy"),
    ):
        seen = set()
        for q in seed_mod.load_curated(name, src):
            if q.leaf_key not in keys:
                unknown_leaf[q.leaf_key] += 1
                continue
            h = q.content_hash()
            if h in seen:
                file_counts[q.leaf_key][f"{src}-duplicate"] += 1
                continue
            seen.add(h)
            file_counts[q.leaf_key][(src, q.difficulty)] += 1

    # a real seeded database must agree with the files
    from app.database import session as dbs
    from app.models import Question, QuestionCategory
    from app.services import migrate

    eng = dbs.make_engine(f"sqlite:///{Path(os.environ['CSC_DATA_DIR']) / 'audit.db'}")
    dbs.set_engine(eng)
    migrate.upgrade(eng)
    with Session(eng) as db:
        seed_mod.ensure_seeded(db)
        db.commit()
        db_counts = {
            k: n
            for k, n in db.execute(
                select(QuestionCategory.leaf_key, func.count(Question.id))
                .join(Question, Question.category_id == QuestionCategory.id, isouter=True)
                .group_by(QuestionCategory.leaf_key)
            )
        }
        n_cat = db.scalar(select(func.count(QuestionCategory.id)))
    mismatch = []
    for k in keys:
        f = sum(v for t, v in file_counts[k].items() if isinstance(t, tuple))
        if f != db_counts.get(k, 0):
            mismatch.append((k, f, db_counts.get(k, 0)))

    # generators exactly as main.lifespan registers them
    registry.clear()
    numerical.register_all()
    analytical.register_all()
    general.register_all()
    wordnet_on = verbal.register_all()
    impl: dict[str, list[str]] = {}
    shared: dict[str, set[str]] = collections.defaultdict(set)
    for k in keys:
        g = registry.get(k)
        if g is None:
            continue
        fns = FAMILIES.get(k) or TABLE.get(k) or []
        names = [qualname(f) for f in fns] or [type(g).__name__]
        impl[k] = names
        for n in names:
            shared[n].add(k)

    probe = {}
    for k in keys:
        g = registry.get(k)
        if g is None:
            continue
        per_d, errs, invalid, nondeterministic, wrong_tag = {}, 0, 0, 0, 0
        for d in (1, 2, 3):
            hashes = set()
            for s in range(draws):
                rng = random.Random(s * 31 + d)
                try:
                    q = g.generate(k, d, rng).shuffled(rng)
                except Exception:  # noqa: BLE001
                    errs += 1
                    continue
                if validate(q):
                    invalid += 1
                if q.difficulty != d:
                    wrong_tag += 1
                hashes.add(q.content_hash())
                if s < 5:
                    rng2 = random.Random(s * 31 + d)
                    if g.generate(k, d, rng2).shuffled(rng2).content_hash() != q.content_hash():
                        nondeterministic += 1
            per_d[d] = hashes
        allh = per_d[1] | per_d[2] | per_d[3]
        overlap = len(per_d[1] & per_d[3]) / max(1, len(per_d[1] | per_d[3]))
        probe[k] = dict(
            unique=len(allh),
            per_d=[len(per_d[d]) for d in (1, 2, 3)],
            errs=errs,
            invalid=invalid,
            nondeterministic=nondeterministic,
            wrong_tag=wrong_tag,
            overlap_1_3=round(overlap, 2),
        )

    rows = []
    for lf in leaves:
        k = lf["key"]
        c = file_counts[k]
        cur = {d: c.get(("curated", d), 0) for d in (1, 2, 3)}
        leg = {d: c.get(("legacy", d), 0) for d in (1, 2, 3)}
        n_cur, n_leg = sum(cur.values()), sum(leg.values())
        gen = k in impl
        source = "+".join([x for x, on in (("generated", gen), ("curated", n_cur), ("legacy", n_leg)) if on]) or "NONE"
        flags = []
        p = probe.get(k)
        if p:
            if p["errs"] or p["invalid"] or p["nondeterministic"] or p["wrong_tag"]:
                flags.append(
                    f"probe problems: errors={p['errs']} invalid={p['invalid']} nondeterministic={p['nondeterministic']} wrong-tag={p['wrong_tag']}"
                )
            if p["unique"] < 40:
                flags.append(f"low variety ({p['unique']} distinct in {3 * draws} draws)")
            if p["overlap_1_3"] > 0.5:
                flags.append("difficulty barely changes the questions")
        else:
            if n_cur + n_leg < 10:
                flags.append(f"only {n_cur + n_leg} stored questions")
            missing = [d for d in (1, 2, 3) if cur[d] + leg[d] == 0]
            if missing:
                flags.append(f"no stored question at difficulty {missing}")
        rows.append(dict(lf, source=source, impl=impl.get(k, []), cur=cur, leg=leg, probe=p, flags=flags))

    # summary
    by_src = collections.Counter(r["source"] for r in rows)
    print(
        f"syllabus: {len(syllabus)} subjects, {len({(lf['subject'], lf['topic_code']) for lf in leaves})} topics, {len(leaves)} leaves; database categories: {n_cat}"
    )
    print("seed questions whose leaf is not in the syllabus:", dict(unknown_leaf) or "none")
    print("file vs database question-count mismatches:", mismatch or "none", "| wordnet generators on:", wordnet_on)
    print("source:", dict(by_src))
    print("generated leaves:", len(impl), "| by subject:", dict(collections.Counter(k[0] for k in impl)))
    print("leaves with flags:", sum(1 for r in rows if r["flags"]))
    print("functions shared by more than one leaf:", sum(1 for v in shared.values() if len(v) > 1), "of", len(shared))
    report = dict(
        rows=rows,
        shared={k: sorted(v) for k, v in shared.items()},
        unknown_leaf=dict(unknown_leaf),
        mismatch=mismatch,
        wordnet=wordnet_on,
    )
    with open(Path(os.environ["CSC_DATA_DIR"]) / "audit.json", "w") as fh:
        json.dump(report, fh, default=str, indent=1)
    if write:
        write_inventory(rows, shared, draws)


def write_inventory(rows, shared, draws) -> None:
    out = [
        "# Leaf inventory (generated)",
        "",
        "Generated by `scripts/audit_leaves.py`; do not edit by hand. Re-run the script after changing seed data or generators.",
        f"Probe: {draws} seeded draws at each difficulty. `cur`/`leg` are stored questions at difficulty 1/2/3 (curated bank, legacy pool).",
        "Variety is the number of distinct questions in the probe; it is a lower bound on the space of questions, not a quality score.",
        "",
    ]
    for subj in "ABCD":
        out += [f"## Subject {subj}", ""]
        topic = None
        for r in [r for r in rows if r["subject"] == subj]:
            if r["topic_code"] != topic:
                topic = r["topic_code"]
                out += [
                    "",
                    f"### {topic} {r['topic_name']}",
                    "",
                    "| Leaf key | Source | Implementation | cur | leg | Probe (distinct d1/d2/d3) | Flags |",
                    "|---|---|---|---|---|---|---|",
                ]
            p = r["probe"]
            pr = f"{p['unique']} ({p['per_d'][0]}/{p['per_d'][1]}/{p['per_d'][2]})" if p else "-"
            impl = (
                "<br>".join(f"`{n}`" + (f" ×{len(shared[n])}" if len(shared[n]) > 1 else "") for n in r["impl"]) or "-"
            )
            cur = "/".join(str(r["cur"][d]) for d in (1, 2, 3))
            leg = "/".join(str(r["leg"][d]) for d in (1, 2, 3))
            out.append(
                f"| `{r['key']}` | {r['source']} | {impl} | {cur} | {leg} | {pr} | {'; '.join(r['flags']) or '-'} |"
            )
        out.append("")
    (ROOT / "docs/LEAF-INVENTORY.md").write_text("\n".join(out))
    print("wrote docs/LEAF-INVENTORY.md")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--draws", type=int, default=100)
    ap.add_argument("--no-write", action="store_true")
    a = ap.parse_args()
    main(a.draws, not a.no_write)
