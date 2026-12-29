"""A tiny propositional-logic evaluator used to verify the claims in the symbolic-logic lessons.

Syntax: names (p, q, r ...), T and F, `not`, `and`, `or`, `->` (right associative), `<->`, parentheses.
Precedence from tightest: not, and, or, ->, <->.
"""

from __future__ import annotations

import ast
import itertools
import operator
import re
from fractions import Fraction

_TOKEN = re.compile(r"<->|->|\(|\)|[A-Za-z_]\w*")


def parse(text: str):
    toks = _TOKEN.findall(text)
    assert "".join(toks) == re.sub(r"\s+", "", text), f"unparsable characters in {text!r}"
    pos = 0

    def peek():
        return toks[pos] if pos < len(toks) else None

    def take(expected=None):
        nonlocal pos
        t = peek()
        assert t is not None and (expected is None or t == expected), f"expected {expected!r} in {text!r}"
        pos += 1
        return t

    def iff():
        node = imp()
        while peek() == "<->":
            take()
            node = ("iff", node, imp())
        return node

    def imp():
        left = disj()
        if peek() == "->":
            take()
            return ("imp", left, imp())
        return left

    def disj():
        node = conj()
        while peek() == "or":
            take()
            node = ("or", node, conj())
        return node

    def conj():
        node = neg()
        while peek() == "and":
            take()
            node = ("and", node, neg())
        return node

    def neg():
        if peek() == "not":
            take()
            return ("not", neg())
        return atom()

    def atom():
        if peek() == "(":
            take("(")
            node = iff()
            take(")")
            return node
        name = take()
        assert name not in {"and", "or", "not"}, f"unexpected {name!r} in {text!r}"
        return ("var", name)

    tree = iff()
    assert pos == len(toks), f"trailing tokens in {text!r}"
    return tree


def evaluate(tree, env: dict[str, bool]) -> bool:
    kind = tree[0]
    if kind == "var":
        name = tree[1]
        if name == "T":
            return True
        if name == "F":
            return False
        return env[name]
    if kind == "not":
        return not evaluate(tree[1], env)
    a = evaluate(tree[1], env)
    if kind == "and":
        return a and evaluate(tree[2], env)
    if kind == "or":
        return a or evaluate(tree[2], env)
    b = evaluate(tree[2], env)
    if kind == "imp":
        return (not a) or b
    if kind == "iff":
        return a == b
    raise AssertionError(kind)


def variables(*texts: str) -> list[str]:
    names = set()
    for text in texts:
        names |= {t for t in _TOKEN.findall(text) if re.match(r"[A-Za-z_]", t)} - {"and", "or", "not", "T", "F"}
    return sorted(names)


def rows(names: list[str]):
    for values in itertools.product([True, False], repeat=len(names)):
        yield dict(zip(names, values, strict=True))


def value(expr: str, env: dict[str, bool]) -> bool:
    return evaluate(parse(expr), env)


def equivalent(a: str, b: str) -> bool:
    names = variables(a, b)
    ta, tb = parse(a), parse(b)
    return all(evaluate(ta, r) == evaluate(tb, r) for r in rows(names))


def valid(premises: list[str], conclusion: str) -> bool:
    names = variables(conclusion, *premises)
    ps, c = [parse(p) for p in premises], parse(conclusion)
    return all(evaluate(c, r) for r in rows(names) if all(evaluate(p, r) for p in ps))


def count_true(expr: str) -> int:
    tree = parse(expr)
    return sum(evaluate(tree, r) for r in rows(variables(expr)))


def classify(expr: str) -> str:
    n, total = count_true(expr), 2 ** len(variables(expr))
    return "tautology" if n == total else "contradiction" if n == 0 else "contingency"


DIRS = ["up", "right", "down", "left"]


def turn(start: str, ops: list[str]) -> str:
    """Direction of an arrow after clockwise turns (cw90, cw180, cw270) and mirror flips (fliplr, flipud)."""
    i = DIRS.index(start)
    for op in ops:
        if op.startswith("cw"):
            assert op in {"cw90", "cw180", "cw270"}, op
            i = (i + int(op[2:]) // 90) % 4
        elif op == "fliplr":
            i = {1: 3, 3: 1}.get(i, i)
        elif op == "flipud":
            i = {0: 2, 2: 0}.get(i, i)
        else:
            raise AssertionError(f"unknown operation {op!r}")
    return DIRS[i]


_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}


def number(expr: str) -> Fraction:
    """Exact value of a plain arithmetic expression (+ - * / and brackets only)."""

    def walk(n):
        if isinstance(n, ast.Expression):
            return walk(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return Fraction(str(n.value))
        if isinstance(n, ast.BinOp) and type(n.op) in _OPS:
            return _OPS[type(n.op)](walk(n.left), walk(n.right))
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -walk(n.operand)
        raise AssertionError(f"unsupported expression {expr!r}")

    return walk(ast.parse(expr, mode="eval"))


def verdict(logic: dict) -> str | int:
    """The answer that the logic check computes for an item. `choose` returns the index of the only option
    equivalent to the target, so it needs a 'correct' option that matches that index."""
    kind = logic["kind"]
    if kind == "eval":
        return "true" if value(logic["expr"], logic["env"]) else "false"
    if kind == "equiv":
        return "equivalent" if equivalent(logic["a"], logic["b"]) else "not equivalent"
    if kind == "valid":
        return "valid" if valid(logic["premises"], logic["conclusion"]) else "invalid"
    if kind == "count":
        return count_true(logic["expr"])
    if kind == "turn":
        return turn(logic["start"], logic["ops"])
    if kind == "num":
        return number(logic["expr"])
    if kind == "class":
        return classify(logic["expr"])
    if kind == "choose":
        hits = [i for i, e in enumerate(logic["option_exprs"]) if equivalent(logic["target"], e)]
        assert len(hits) == 1, f"exactly one option must be equivalent to {logic['target']!r}, got {hits}"
        return hits[0]
    raise AssertionError(f"unknown logic kind {kind!r}")
