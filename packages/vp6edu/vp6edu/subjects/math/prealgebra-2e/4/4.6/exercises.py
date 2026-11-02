"""Exercises for 4.6 Add and Subtract Mixed Numbers: with a common denominator, with
carrying and borrowing, with different denominators, and problems in words."""

import math
from fractions import Fraction

from vp6edu.answers import Exercise, Number


def _m(q):
    """A Fraction as a mixed number in TeX."""
    whole, part = divmod(abs(q), 1)
    sign = "-" if q < 0 else ""
    if part == 0:
        return f"{sign}{whole}"
    return sign + (f"{whole}" if whole else "") + \
        f"\\frac{{{part.numerator}}}{{{part.denominator}}}"


def _mixed(rng, c, low=1, high=9):
    return rng.randint(low, high) + Fraction(rng.choice([n for n in range(1, c)
                                                         if math.gcd(n, c) == 1]), c)


def add_with_a_common_denominator(rng):
    c = rng.randint(3, 12)
    p = rng.randint(1, 9) + Fraction(rng.randint(1, c - 2), c)
    room = c - 1 - (p % 1 * c).numerator
    q = rng.randint(1, 9) + Fraction(rng.randint(1, max(room, 1)), c)
    return Exercise(f"Add: ${_m(p)} + {_m(q)}$", Number(p + q, form="mixed"),
                    hints=["Add the whole numbers, then the fractions."],
                    solution=f"${_m(p)} + {_m(q)} = {_m(p + q)}$", skill="adding")


def add_with_a_carry(rng):
    c = rng.randint(3, 12)
    a = rng.randint(2, c - 1)
    b = rng.randint(c - a + 1, c - 1) if c - a + 1 <= c - 1 else c - 1
    p, q = rng.randint(1, 9) + Fraction(a, c), rng.randint(1, 9) + Fraction(b, c)
    return Exercise(f"Add: ${_m(p)} + {_m(q)}$", Number(p + q, form="mixed"),
                    hints=["The fractions add up to more than one whole: carry it."],
                    solution=f"Wholes ${int(p) + int(q)}$, fractions $\\frac{{{a + b}}}{{{c}}}$: "
                             f"${_m(p + q)}$.", skill="carrying a whole")


def subtract_with_a_common_denominator(rng):
    c = rng.randint(3, 12)
    b = rng.randint(1, c - 2)
    a = rng.randint(b + 1, c - 1)
    p, q = rng.randint(5, 12) + Fraction(a, c), rng.randint(1, 4) + Fraction(b, c)
    return Exercise(f"Subtract: ${_m(p)} - {_m(q)}$", Number(p - q, form="simplest"),
                    hints=["Subtract the fractions, then the whole numbers."],
                    solution=f"${_m(p)} - {_m(q)} = {_m(p - q)}$", skill="subtracting")


def subtract_with_borrowing(rng):
    c = rng.randint(3, 12)
    a = rng.randint(1, c - 2)
    b = rng.randint(a + 1, c - 1)
    p, q = rng.randint(5, 12) + Fraction(a, c), rng.randint(1, 4) + Fraction(b, c)
    wrong = int(p) - int(q) + Fraction(b - a, c)
    return Exercise(f"Subtract: ${_m(p)} - {_m(q)}$", Number(p - q, form="simplest", mistakes={
                        str(wrong.numerator // wrong.denominator) + " " +
                        str(Fraction(b - a, c)): "The first fraction is smaller: borrow a "
                                                 "whole."}),
                    hints=[f"$\\frac{{{a}}}{{{c}}}$ is less than $\\frac{{{b}}}{{{c}}}$: "
                           f"borrow 1 as $\\frac{{{c}}}{{{c}}}$.",
                           f"${_m(p)} = {int(p) - 1}\\frac{{{a + c}}}{{{c}}}$."],
                    solution=f"${int(p) - 1}\\frac{{{a + c}}}{{{c}}} - {_m(q)} = {_m(p - q)}$",
                    skill="borrowing a whole")


def whole_minus_a_mixed_number(rng):
    c = rng.randint(2, 9)
    n = rng.randint(4, 12)
    q = rng.randint(1, n - 2) + Fraction(rng.randint(1, c - 1), c)
    return Exercise(f"Subtract: ${n} - {_m(q)}$", Number(n - q, form="simplest"),
                    hints=[f"Write ${n}$ as ${n - 1}\\frac{{{c}}}{{{c}}}$."],
                    solution=f"${n - 1}\\frac{{{c}}}{{{c}}} - {_m(q)} = {_m(n - q)}$",
                    skill="borrowing a whole")


def add_with_different_denominators(rng):
    b, d = rng.sample((2, 3, 4, 5, 6, 8), 2)
    p, q = _mixed(rng, b), _mixed(rng, d)
    return Exercise(f"Add: ${_m(p)} + {_m(q)}$", Number(p + q, form="mixed"),
                    hints=["Rewrite the fractions with the LCD, then add.",
                           "Carry a whole if the fractions make one."],
                    solution=f"${_m(p)} + {_m(q)} = {_m(p + q)}$", skill="different denominators")


def subtract_with_different_denominators(rng):
    b, d = rng.sample((2, 3, 4, 5, 6, 8), 2)
    p, q = _mixed(rng, b, 6, 12), _mixed(rng, d, 1, 5)
    return Exercise(f"Subtract: ${_m(p)} - {_m(q)}$", Number(p - q, form="simplest"),
                    hints=["Rewrite the fractions with the LCD.",
                           "Borrow a whole if the first fraction is smaller."],
                    solution=f"${_m(p)} - {_m(q)} = {_m(p - q)}$", skill="different denominators")


def smaller_minus_larger(rng):
    c = rng.randint(3, 8)
    p, q = _mixed(rng, c, 1, 3), _mixed(rng, c, 5, 8)
    return Exercise(f"Subtract: ${_m(p)} - {_m(q)}$", Number(p - q, form="simplest"),
                    hints=["The answer is negative: subtract the smaller from the larger and "
                           "make it negative."],
                    solution=f"$-({_m(q)} - {_m(p)}) = {_m(p - q)}$", skill="subtracting")


def total_rainfall(rng):
    days = [_mixed(rng, rng.choice((2, 4, 8)), 0, 2) for _ in range(3)]
    total = sum(days)
    return Exercise("Rain fell on three days: " + ", ".join(f"${_m(d)}$" for d in days) +
                    " inches. What was the total, in inches?", Number(total, form="simplest"),
                    hints=["Add the whole numbers and the fractions (with the LCD)."],
                    solution=f"${' + '.join(_m(d) for d in days)} = {_m(total)}$ inches.",
                    skill="word problems")


def board_left(rng):
    board = rng.randint(6, 12)
    cut = _mixed(rng, rng.choice((2, 3, 4, 8)), 1, board - 2)
    return Exercise(f"A board is {board} feet long. A piece ${_m(cut)}$ feet long is cut off. How "
                    "long is the rest, in feet?", Number(board - cut, form="simplest"),
                    hints=[f"Borrow a whole from ${board}$."],
                    solution=f"${board} - {_m(cut)} = {_m(board - cut)}$ feet.",
                    skill="word problems")


def hours_worked(rng):
    a, b = _mixed(rng, 4, 2, 6), _mixed(rng, 3, 2, 6)
    return Exercise(f"Mia worked ${_m(a)}$ hours on Monday and ${_m(b)}$ hours on Tuesday. How "
                    "many hours did she work in all?", Number(a + b, form="simplest"),
                    hints=["The LCD of quarters and thirds is 12."],
                    solution=f"${_m(a)} + {_m(b)} = {_m(a + b)}$ hours.", skill="word problems")
