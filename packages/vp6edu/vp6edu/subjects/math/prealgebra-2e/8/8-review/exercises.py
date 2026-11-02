"""Exercises for the Chapter 8 review: makers from each section's exercises.py (loaded
from the folders beside this one), then problems that mix the sections."""

from fractions import Fraction
from pathlib import Path

from vp6edu.answers import Exercise, Solutions, load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4 = (load_exercises(_CHAPTER / section / "exercises.py")
                      for section in ("8.1", "8.2", "8.3", "8.4"))


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def adding_and_subtracting(rng):
    return _from(_s1.fractions, rng, "8.1")


def simplifying_first(rng):
    return _from(_s1.distribute_first, rng, "8.1")


def multiplying_by_the_reciprocal(rng):
    return _from(_s2.multiply_by_the_reciprocal, rng, "8.2")


def dividing(rng):
    return _from(_s2.divide_both_sides, rng, "8.2")


def both_sides(rng):
    return _from(_s3.both_kinds_on_both_sides, rng, "8.3")


def parentheses(rng):
    return _from(_s3.with_parentheses, rng, "8.3")


def special_cases(rng):
    return _from(_s3.no_solution, rng, "8.3")


def clearing_fractions(rng):
    return _from(_s4.variable_over_numbers, rng, "8.4")


def clearing_decimals(rng):
    return _from(_s4.decimal_coefficients, rng, "8.4")


def phone_plans(rng):
    texts = rng.randint(5, 40) * 10
    per_text = Fraction(rng.choice((5, 10, 20, 25)), 100)
    base = rng.randint(10, 30)
    other = base + per_text * texts
    return Exercise(f"A phone plan costs \\${base} a month plus \\${float(per_text):.2f} a text; "
                    f"another costs \\${float(other):g} a month with free texts. Solve "
                    f"${base} + {float(per_text):g}t = {float(other):g}$ for the number of texts "
                    "$t$ at which they cost the same.", Solutions([texts], variable="t"),
                    hints=[f"Subtract ${base}$, then divide by ${float(per_text):g}$."],
                    solution=f"${float(per_text):g}t = {float(other - base):g}$, so $t = {texts}$.",
                    skill="mixed problems")


def a_number(rng):
    n, k, a = rng.randint(2, 30), rng.randint(2, 4), rng.randint(1, 15)
    b = (k - 1) * n - a
    return Exercise(f"{['', '', 'Twice', 'Three times', 'Four times'][k]} a number, decreased "
                    f"by {a}, is the number {'increased' if b >= 0 else 'decreased'} by {abs(b)}. "
                    "What is the number?", Solutions([n], variable="n"),
                    hints=[f"${k}n - {a} = n {'+' if b >= 0 else '-'} {abs(b)}$."],
                    solution=f"${k - 1}n = {b + a}$, so $n = {n}$.", skill="mixed problems")
