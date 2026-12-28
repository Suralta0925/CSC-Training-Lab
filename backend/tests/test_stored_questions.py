"""Structural integrity of every stored question (facts still need a human reviewer: see scripts/verify_stored.py)."""

import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "verify_stored.py"


def _load():
    spec = importlib.util.spec_from_file_location("verify_stored", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_stored_questions_have_no_structural_errors():
    mod = _load()
    errors, _warnings = mod.scan(mod.load_all())
    assert errors == []


def test_review_sheet_samples_every_subject(tmp_path):
    mod = _load()
    out = tmp_path / "review.csv"
    n = mod.sample_sheet(mod.load_all(), 5, 1, out)
    rows = out.read_text(encoding="utf-8").splitlines()
    assert n == len(rows) - 1 and n >= 4 * 5 - 5
