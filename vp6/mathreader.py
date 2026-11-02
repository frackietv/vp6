"""Reading typed maths: ``read`` turns what a person types (``2x + 1``,
``x^2``, ``x²``, ``3(x+1)``, ``sqrt(x)``, ``√x``, ``π``, ``½``, ``2 1/3``,
``25%``, ``1,000``, ``×``, ``÷``, ``−``, ``|x|``, ``sin x``) into a ``Node`` tree,
leniently; ``Unreadable`` says why it can't. The Graph plots such formulas
(``graph.function_of``) and gives the number line's intervals as ``Interval``s.

Pure Python (no Qt).
"""

from __future__ import annotations

import math
import re
import unicodedata
from collections import namedtuple
from dataclasses import dataclass
from fractions import Fraction


class Unreadable(ValueError):
    """Text that can't be read as maths; the message says why."""


@dataclass(frozen=True)
class Interval:
    """A part of the number line: from ``low`` to ``high`` (±math.inf for no
    end), each end included or not."""
    low: object = -math.inf
    high: object = math.inf
    low_closed: bool = False
    high_closed: bool = False

    def __str__(self):
        def text(x):
            return ("-∞" if x < 0 else "∞") if math.isinf(x) else f"{x:g}"
        if self.low == self.high:
            return "{" + text(self.low) + "}"
        return (("[" if self.low_closed else "(") + f"{text(self.low)}, {text(self.high)}"
                + ("]" if self.high_closed else ")"))


# --- reading -------------------------------------------------------------------------------

_REPLACEMENTS = [  # (spaces, invisible times and dashes by their code points)
    ("−", "-"), (chr(0x2013), "-"), (chr(0x2010), "-"), (chr(0x2011), "-"),
    (chr(0x2012), "-"), ("×", "*"), ("·", "*"), ("⋅", "*"), ("∙", "*"),
    ("✕", "*"), ("∗", "*"), ("÷", "/"), ("∕", "/"), ("⁄", "/"),
    ("≤", "<="), ("⩽", "<="), ("≥", ">="), ("⩾", ">="), ("≠", "!="),
    ("=<", "<="), ("=>", ">="), ("**", "^"), ("√", " sqrt "), ("∛", " cbrt "),
    ("π", " pi "), ("∞", " inf "), ("∪", " U "), ("⟨", "("),
    ("⟩", ")"), ("〈", "("), ("〉", ")"), (chr(0xa0), " "), (chr(0x2009), " "),
    (chr(0x202f), " "), (chr(0x2061), ""), (chr(0x2062), "*"),
]
_SUPERSCRIPT = re.compile("[⁰¹²³⁴-⁹⁻⁺]+")
_FROM_SUPERSCRIPT = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸"
                                  "⁹⁻⁺", "0123456789-+")
_GREEK = {"theta": "θ", "alpha": "α", "beta": "β", "phi": "φ",
          "lambda": "λ", "sigma": "σ", "delta": "δ", "mu": "μ"}
_FUNCTIONS = {"sqrt", "cbrt", "sin", "cos", "tan", "sec", "csc", "cot", "arcsin", "arccos",
              "arctan", "asin", "acos", "atan", "ln", "log", "exp", "abs"}
_CONSTANTS = {"pi", "inf", "infinity"}
_WORDS = {"or", "and"}
_NAMES = sorted(_FUNCTIONS | _CONSTANTS | _WORDS | set(_GREEK), key=len, reverse=True)
_RELATIONS = ("=", "<", ">", "<=", ">=", "!=")
_NUMBER = re.compile(r"(\d+)(\.\d*)?|\.()(\d+)")
_NUMBER_GROUPED = re.compile(r"(\d{1,3}(?:,\d{3})+(?![\d]|,\d)|\d+)(\.\d*)?|\.()(\d+)")
_EXPONENT = re.compile(r"[eE][+-]?\d+(?![^\W\d_])")
_OPERATORS = set("+-*/^()[]{}|,;!%=<>±")

_Token = namedtuple("_Token", "kind value text space")  # kind: "num", "name" or "op"


def _normalize(text: str) -> str:
    """Typed maths with its Unicode spelled the plain way (×, −, ², √, π, ½...)."""
    text = _SUPERSCRIPT.sub(lambda m: "^(" + m.group(0).translate(_FROM_SUPERSCRIPT) + ")",
                            str(text))
    for old, new in _REPLACEMENTS:
        text = text.replace(old, new)
    out = []
    for i, ch in enumerate(text):
        parts = unicodedata.decomposition(ch).split()
        if parts[:1] == ["<fraction>"]:  # (½: a mixed number after digits)
            digits = "".join(chr(int(p, 16)) for p in parts[1:]).replace("⁄", "/")
            out.append(f" {digits}" if i and text[i - 1].isdigit() else f"({digits})")
        else:
            out.append(ch)
    return "".join(out)


def _tokens(text: str, thousands: bool = True) -> list:
    text = _normalize(text)
    number = _NUMBER_GROUPED if thousands else _NUMBER
    tokens, i, space = [], 0, False
    while i < len(text):
        ch = text[i]
        if ch.isspace():
            space, i = True, i + 1
            continue
        match = number.match(text, i)
        if match:
            literal = match.group(0).replace(",", "")
            end = match.end()
            exponent = _EXPONENT.match(text, end)
            if exponent:
                literal += exponent.group(0)
                end = exponent.end()
            kind = "sci" if exponent else ("dec" if "." in literal else "int")
            tokens.append(_Token("num", Fraction(literal if literal[0] != "." else "0" + literal),
                                 (kind, text[i:end]), space))
        elif ch.isalpha():
            end = i
            while end < len(text) and text[end].isalpha():
                end += 1
            run, pos = text[i:end], 0
            while pos < len(run):
                lower = run[pos:].lower()
                name = next((n for n in _NAMES if lower.startswith(n)), None)
                if name is None:
                    tokens.append(_Token("name", run[pos], run[pos], space if not pos else False))
                    pos += 1
                else:
                    tokens.append(_Token("name", _GREEK.get(name, name), run[pos:pos + len(name)],
                                         space if not pos else False))
                    pos += len(name)
        elif text[i:i + 2] in ("<=", ">=", "!="):
            tokens.append(_Token("op", text[i:i + 2], text[i:i + 2], space))
            end = i + 2
        elif ch in _OPERATORS:
            tokens.append(_Token("op", ch, ch, space))
            end = i + 1
        else:
            raise Unreadable(f"I can't read “{ch}”.")
        i, space = end, False
    return tokens


class Node:
    """A piece of a formula that ``read`` made: ``op`` is ``num`` (``value`` a
    Fraction, ``kind`` int/dec/sci, ``text`` as typed), ``mixed``, ``var`` and
    ``const`` (``value`` the name), ``neg``, ``add``, ``sub``, ``mul``,
    ``div``, ``pow``, ``func`` (``value`` the function), ``abs``, ``percent``
    or ``fact``, with its ``args``."""
    __slots__ = ("op", "args", "value", "kind", "text")

    def __init__(self, op, *args, value=None, kind="", text=""):
        self.op, self.args, self.value, self.kind, self.text = op, args, value, kind, text

    def variables(self) -> set[str]:
        """The letters it uses (``e`` is Euler's number, not a letter)."""
        if self.op == "var":
            return set() if self.value == "e" else {self.value}
        return set().union(*(arg.variables() for arg in self.args)) if self.args else set()

    def __repr__(self):
        return f"Node({_show(self)!r})"

    def __str__(self):
        return _show(self)


class _Parser:
    def __init__(self, tokens):
        self.tokens, self.i, self.bars = tokens, 0, 0

    def peek(self, k=0):
        j = self.i + k
        return self.tokens[j] if 0 <= j < len(self.tokens) else None

    def at(self, *ops, k=0) -> bool:
        token = self.peek(k)
        return token is not None and token.kind == "op" and token.value in ops

    def take(self):
        self.i += 1
        return self.tokens[self.i - 1]

    def done(self) -> bool:
        return self.i >= len(self.tokens)

    def whole(self) -> Node:
        node = self.expression()
        if not self.done():
            self.leftover()
        return node

    def chain(self) -> list:
        """An expression or a chain of relations: [node, op, node, op, node...]."""
        items = [self.expression()]
        while self.at(*_RELATIONS):
            items += [self.take().value, self.expression()]
        if not self.done():
            self.leftover()
        return items

    def leftover(self):
        token, before = self.peek(), self.peek(-1)
        if token.kind == "num" and before is not None:
            shown = before.text[1] if before.kind == "num" else before.text
            raise Unreadable(f"A number can't follow “{shown}” like that: use * to "
                             "multiply, or ^ for a power.")
        if token.kind == "op" and token.value in ")]}":
            raise Unreadable(f"There's a “{token.value}” without its opening bracket.")
        if token.kind == "op" and token.value in _RELATIONS:
            raise Unreadable(f"There's a “{token.value}” where I expected just an expression.")
        text = token.text[1] if token.kind == "num" else token.text
        raise Unreadable(f"I can't read “{text}” there.")

    def expression(self) -> Node:
        node = self.term()
        while self.at("+", "-"):
            op = "add" if self.take().value == "+" else "sub"
            node = Node(op, node, self.term())
        return node

    def term(self) -> Node:
        node = self.unary()
        while True:
            if self.at("*", "/"):
                op = "mul" if self.take().value == "*" else "div"
                node = Node(op, node, self.unary())
            elif self.starts_factor():
                node = Node("mul", node, self.power(), kind="implicit")
            else:
                return node

    def starts_factor(self) -> bool:
        token = self.peek()
        if token is None:
            return False
        if token.kind == "name":
            return token.value not in _WORDS
        if token.kind == "num":  # ((x + 3)2, |x|3: a number after a bracket)
            before = self.peek(-1)
            closing = (")", "]", "}") if self.bars else (")", "]", "}", "|")
            return before.kind == "op" and before.value in closing
        return token.kind == "op" and (token.value in ("(", "[", "{")
                                       or (token.value == "|" and not self.bars))

    def unary(self) -> Node:
        if self.at("-"):
            self.take()
            return Node("neg", self.unary())
        if self.at("+"):
            self.take()
            return self.unary()
        return self.power()

    def power(self) -> Node:
        base = self.postfix()
        if self.at("^"):
            self.take()
            return Node("pow", base, self.unary())
        return base

    def postfix(self) -> Node:
        node = self.atom()
        while self.at("!", "%"):
            node = Node("fact" if self.take().value == "!" else "percent", node)
        return node

    def atom(self) -> Node:
        token = self.peek()
        if token is None:
            raise Unreadable("Something's missing at the end.")
        if token.kind == "num":
            self.take()
            node = Node("num", value=token.value, kind=token.text[0], text=token.text[1])
            if self._mixed(token):
                numerator = self.take()
                self.take()
                denominator = self.take()
                node = Node("mixed", node, *(Node("num", value=t.value, kind="int", text=t.text[1])
                                             for t in (numerator, denominator)))
            return node
        if token.kind == "name":
            self.take()
            name = token.value
            if name in _FUNCTIONS:
                exponent = None
                if self.at("^"):
                    self.take()
                    exponent = self.postfix()
                if self.peek() is None:
                    raise Unreadable(f"What is {name} of? Something's missing after it.")
                argument = (self.group() if self.at("(", "[", "{")
                            else self.unary() if self.at("-") else self.power())
                node = (Node("abs", argument) if name == "abs"
                        else Node("func", argument, value=name))
                return Node("pow", node, exponent) if exponent is not None else node
            if name in _CONSTANTS:
                return Node("const", value="inf" if name == "infinity" else name)
            if name in _WORDS:
                raise Unreadable(f"“{token.text}” can't go there.")
            return Node("var", value=name)
        if self.at("(", "[", "{"):
            return self.group()
        if self.at("|"):
            self.take()
            self.bars += 1
            inner = self.expression()
            if not self.at("|"):
                raise Unreadable("An absolute value's closing “|” is missing.")
            self.take()
            self.bars -= 1
            return Node("abs", inner)
        if token.value in ")]}":
            raise Unreadable(f"Something's missing before “{token.value}”.")
        raise Unreadable(f"Something's missing before “{token.text}”.")

    def group(self) -> Node:
        self.take()
        bars, self.bars = self.bars, 0
        inner = self.expression()
        self.bars = bars
        if not self.at(")", "]", "}"):
            if self.done():
                raise Unreadable("A closing bracket is missing.")
            self.leftover()
        self.take()
        return inner

    def _mixed(self, whole) -> bool:
        """2 1/3: a whole number, a space, then a fraction of whole numbers."""
        a, slash, b, after, before = (self.peek(), self.peek(1), self.peek(2), self.peek(3),
                                      self.peek(-2))
        return (whole.text[0] == "int" and a is not None and a.kind == "num" and a.space
                and a.text[0] == "int" and slash is not None and slash.kind == "op"
                and slash.value == "/" and b is not None and b.kind == "num"
                and b.text[0] == "int" and not (after is not None and after.kind == "op"
                                                and after.value in "^/")
                and not (before is not None and before.kind == "op" and before.value in "^/"))


def read(text: str, thousands: bool = True) -> Node:
    """A formula as a student types it (``2x``, ``x^2``, ``3(x+1)``, ``√x``, ``½``,
    ``2 1/3``, ``25%``, ``1,000``...). Raises ``Unreadable`` saying why it can't.
    ``thousands`` reads ``1,000`` as a thousand (lists turn it off)."""
    tokens = _tokens(text, thousands)
    if not tokens:
        raise Unreadable("There's nothing to read.")
    return _Parser(tokens).whole()


def _read_chain(text, thousands=True) -> list:
    tokens = _tokens(text, thousands)
    if not tokens:
        raise Unreadable("There's nothing to read.")
    return _Parser(tokens).chain()


_PRECEDENCE = {"add": 1, "sub": 1, "mul": 2, "div": 2, "neg": 3, "pow": 4}


def _show(node: Node, outer: int = 0) -> str:
    op = node.op
    if op == "num":
        text = node.text
    elif op == "mixed":
        text = " ".join([_show(node.args[0]), f"{_show(node.args[1])}/{_show(node.args[2])}"])
    elif op in ("var", "const"):
        text = {"pi": "π", "inf": "∞"}.get(node.value, node.value)
    elif op == "func":
        argument = node.args[0]
        inner = _show(argument, 5)
        if node.value == "sqrt":
            return "√" + inner
        return f"{node.value}({_show(argument)})"
    elif op == "abs":
        return f"|{_show(node.args[0])}|"
    elif op in ("percent", "fact"):
        return _show(node.args[0], 5) + ("%" if op == "percent" else "!")
    elif op == "neg":
        text = "-" + _show(node.args[0], 3)
    else:
        a, b = node.args
        level = _PRECEDENCE[op]
        if op == "mul" and node.kind == "implicit":
            text = _show(a, level) + _show(b, level + 1)
        else:
            symbol = {"add": " + ", "sub": " - ", "mul": "·", "div": "/", "pow": "^"}[op]
            left, right = (level + 1, level) if op == "pow" else (level, level + 1)
            text = _show(a, left) + symbol + _show(b, right)
        return f"({text})" if level < outer else text
    return f"({text})" if outer >= 5 and op in ("neg", "mixed") else text
