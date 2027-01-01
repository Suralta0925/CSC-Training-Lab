"""Shared helpers for numerical generators: exact arithmetic, formatting, distractor building."""

import random
from collections.abc import Callable
from decimal import Decimal
from fractions import Fraction

from app.generators.base import GenerationError, QuestionDraft

FAMILIES: dict[str, list[Callable]] = {}
META: dict[str, tuple[str, str]] = {}
SLIP = "This value does not satisfy the conditions of the problem; recheck each step."


def fam(prefix: str, *names: str, concept: str, tip: str):
    def deco(fn):
        for n in names:
            key = f"{prefix}/{n}"
            FAMILIES.setdefault(key, []).append(fn)
            META.setdefault(key, (concept, tip))
        return fn

    return deco


def fmt(x) -> str:
    if isinstance(x, bool):
        return str(x)
    if isinstance(x, Fraction):
        return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"
    if isinstance(x, Decimal):
        t = format(x.normalize(), "f")
        return t if "." not in t else t.rstrip("0").rstrip(".")
    if isinstance(x, float):
        s = f"{x:.4f}".rstrip("0").rstrip(".")
        return "0" if s in ("-0", "") else s
    if isinstance(x, int):
        return f"{x:,}"
    return str(x)


def pct(x) -> str:
    """A percent for display: whole numbers stay whole, anything else is a rounded decimal, never a fraction like 260/7."""
    if isinstance(x, Fraction) and x.denominator != 1:
        x = float(x)
    if isinstance(x, float):
        s = f"{x:.2f}".rstrip("0").rstrip(".")
        return "0%" if s in ("-0", "") else f"{s}%"
    return f"{fmt(x)}%"


def peso(x) -> str:
    return "₱" + fmt(x)


def num(x) -> str:
    return fmt(x)


def pad(correct, k: int):
    if isinstance(correct, Fraction):
        return correct + Fraction(k, correct.denominator or 1)
    if isinstance(correct, Decimal):
        exp = correct.as_tuple().exponent
        return correct + Decimal(k) / Decimal(10) ** max(0, -exp if isinstance(exp, int) else 0)
    if isinstance(correct, float):
        return round(correct + 0.5 * k, 4)
    return correct + k


def mk(
    leaf: str,
    d: int,
    stem: str,
    correct,
    wrongs: list,
    why: str,
    *,
    concept: str = "",
    tip: str = "",
    show: Callable = fmt,
    steps: list[str] | None = None,
) -> QuestionDraft:
    opts = [(show(correct), why)]
    seen = {opts[0][0]}
    for v, reason in wrongs:
        s = show(v)
        if s not in seen and len(opts) < 4:
            seen.add(s)
            opts.append((s, reason or SLIP))
    k = 1
    while len(opts) < 4 and k < 20 and isinstance(correct, (int, float, Fraction, Decimal)):
        for sign in (1, -1):
            v = pad(correct, sign * k)
            s = show(v)
            ok_range = not (isinstance(correct, int) and correct >= 0 and v < 0)
            if len(opts) < 4 and s not in seen and ok_range:
                seen.add(s)
                opts.append((s, SLIP))
        k += 1
    import re

    m1, m2 = re.fullmatch(r"(\d+)/(\d+)", str(correct)), re.fullmatch(r"(\d+) (\d+)/(\d+)", str(correct))
    k = 1
    while len(opts) < 4 and k < 20 and isinstance(correct, str) and (m1 or m2):
        for sign in (1, -1):
            if m1:
                s = f"{int(m1[1]) + sign * k}/{m1[2]}"
            else:
                assert m2 is not None
                s = f"{int(m2[1]) + sign * k} {m2[2]}/{m2[3]}"
            if len(opts) < 4 and s not in seen and not s.startswith(("0/", "-")):
                seen.add(s)
                opts.append((s, SLIP))
        k += 1
    if len(opts) < 4:
        raise GenerationError(f"could not build four distinct options for {leaf}")
    extra = {"steps": steps} if steps else {}
    return QuestionDraft(
        leaf_key=leaf,
        difficulty=d,
        stem=stem,
        options=[o[0] for o in opts],
        answer=0,
        explanations=[o[1] for o in opts],
        extra=extra,
        concept=concept,
        tip=tip,
    )


class FamilyGenerator:
    """Generator for a set of categories; each category may have several problem families."""

    def __init__(self):
        self.leaf_keys = sorted(FAMILIES)

    def generate(self, leaf_key: str, difficulty: int, rng: random.Random) -> QuestionDraft:
        fn = rng.choice(FAMILIES[leaf_key])
        q = fn(rng, difficulty, leaf_key)
        q.concept = q.concept or META[leaf_key][0]
        q.tip = q.tip or META[leaf_key][1]
        return q


def big(r: random.Random, d: int) -> int:
    lo, hi = [(12, 99), (105, 999), (1005, 9999)][d - 1]
    return r.randint(lo, hi)
