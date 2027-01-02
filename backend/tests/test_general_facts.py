"""Fact-table generators for General Information: shape checks, syllabus keys, validity, and wrong-option explanations."""

import json
import random
from collections import defaultdict

import pytest
from app.generators import general, registry
from app.generators.general.facts import CLASS_POOLS, TERM_POOLS
from app.services.seed import SEED_DIR
from app.validators.question import validate


@pytest.fixture(scope="module", autouse=True)
def _register():
    registry.clear()
    general.register_all()
    yield
    registry.clear()


def syllabus_keys() -> set[str]:
    return {
        leaf["key"] for subject in json.loads((SEED_DIR / "syllabus.json").read_text()) for leaf in subject["leaves"]
    }


def all_leaves() -> set[str]:
    leaves = {r.leaf for p in TERM_POOLS for r in p.rows}
    return leaves | {i.leaf for p in CLASS_POOLS for i in p.items}


def test_every_fact_row_points_at_a_real_leaf():
    assert all_leaves() <= syllabus_keys()
    assert set(registry.registered()) == all_leaves()


def test_term_pools_have_no_ambiguous_clues():
    for p in TERM_POOLS:
        assert len({r.answer for r in p.rows}) >= 4, p.name
        clues = defaultdict(set)
        for r in p.rows:
            clues[r.clue].add(r.answer)
        assert all(len(a) == 1 for a in clues.values()), p.name  # one clue, one answer
        assert len({(r.answer, r.clue) for r in p.rows}) == len(p.rows), p.name


def test_class_pools_put_each_item_in_one_class_and_every_class_has_three_others_to_draw_from():
    for p in CLASS_POOLS:
        seen = defaultdict(set)
        for i in p.items:
            assert i.cls in p.classes, (p.name, i.item)
            seen[i.item].add(i.cls)
        assert all(len(c) == 1 for c in seen.values()), p.name
        for cls in p.classes:
            assert sum(1 for i in p.items if i.cls != cls) >= 3, (p.name, cls)


def test_every_leaf_generates_valid_questions_deterministically():
    for leaf in registry.registered():
        for seed in range(25):
            d = 1 + seed % 3
            a = registry.get(leaf).generate(leaf, d, random.Random(seed))
            b = registry.get(leaf).generate(leaf, d, random.Random(seed))
            assert a.content_hash() == b.content_hash()
            assert a.leaf_key == leaf
            assert validate(a.shuffled(random.Random(seed))) == [], (leaf, seed)


def test_wrong_options_are_explained_with_what_they_really_are():
    """Independent of the generator: find each wrong option's own row in the tables and check the explanation names it."""
    term_rows = [r for p in TERM_POOLS for r in p.rows]
    item_rows = {i.item.lower(): (p, i) for p in CLASS_POOLS for i in p.items}
    checked = 0
    for leaf in registry.registered():
        for seed in range(30):
            r = random.Random(seed)
            q = registry.get(leaf).generate(leaf, 1 + seed % 3, r).shuffled(r)
            for n, (opt, why) in enumerate(zip(q.options, q.explanations, strict=True)):
                if n == q.answer:
                    continue
                if opt.lower() in item_rows:
                    pool, item = item_rows[opt.lower()]
                    assert pool.classes[item.cls] in why, (opt, why)
                    checked += 1
                elif opt in {c for p in CLASS_POOLS for c in p.classes}:
                    checked += 1  # class names: the explanation states the item's real class phrase
                    assert "; it is " in why
                else:
                    rows = [x for x in term_rows if x.answer == opt or f"It {x.clue}" == opt]
                    assert rows, (leaf, opt)
                    assert any(x.answer in why for x in rows), (opt, why)
                    checked += 1
    assert checked > 500


def test_fact_tables_cover_most_d_leaves():
    for prefix, need in (("D4/", 50), ("D2/", 30), ("D1/", 50), ("D3/", 40)):
        leaves = {k for k in syllabus_keys() if k.startswith(prefix)}
        assert len(leaves & set(registry.registered())) >= need, prefix
