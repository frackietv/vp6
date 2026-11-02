"""Exercises for the Chapter 4 review: makers from each section's exercises.py (loaded
from the folders beside this one), then problems that mix the sections."""

from fractions import Fraction
from pathlib import Path

from vp6edu.answers import Exercise, Number, load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4, _s5, _s6, _s7 = (load_exercises(_CHAPTER / section / "exercises.py")
                                     for section in ("4.1", "4.2", "4.3", "4.4", "4.5", "4.6",
                                                     "4.7"))


def _f(q):
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return f"{'-' if q < 0 else ''}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def _m(q):
    whole, part = divmod(abs(q), 1)
    if part == 0:
        return f"{'-' if q < 0 else ''}{whole}"
    return ("-" if q < 0 else "") + (f"{whole}" if whole else "") + _f(part)


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def mixed_numbers(rng):
    return _from(_s1.improper_to_mixed, rng, "4.1")


def equivalent_fractions(rng):
    return _from(_s1.equivalent_numerator, rng, "4.1")


def simplifying(rng):
    return _from(_s2.simplify_a_fraction, rng, "4.2")


def multiplying(rng):
    return _from(_s2.multiply_with_signs, rng, "4.2")


def dividing(rng):
    return _from(_s2.divide_two_fractions, rng, "4.2")


def mixed_number_products(rng):
    return _from(_s3.multiply_mixed_numbers, rng, "4.3")


def complex_fractions(rng):
    return _from(_s3.a_complex_fraction, rng, "4.3")


def common_denominators(rng):
    return _from(_s4.subtract_to_a_negative, rng, "4.4")


def different_denominators(rng):
    return _from(_s5.add_with_different_denominators, rng, "4.5")


def borrowing(rng):
    return _from(_s6.subtract_with_borrowing, rng, "4.6")


def solving(rng):
    return _from(_s7.multiply_by_the_reciprocal, rng, "4.7")


def part_of_a_recipe(rng):
    amount = rng.randint(1, 4) + Fraction(rng.choice((1, 3)), 4)
    k = rng.choice([Fraction(1, 2), Fraction(2, 3), Fraction(3, 4), Fraction(1, 3)])
    return Exercise(f"A recipe needs ${_m(amount)}$ cups of flour. How many cups are needed for "
                    f"${_f(k)}$ of the recipe?", Number(amount * k, form="simplest"),
                    hints=["*Of* means multiply: write the mixed number as an improper "
                           "fraction first."],
                    solution=f"${_f(amount)} \\cdot {_f(k)} = {_m(amount * k)}$ cups.",
                    skill="mixed problems")


def pieces_of_rope(rng):
    piece = rng.randint(1, 2) + Fraction(rng.choice((1, 3)), 4)
    count = rng.randint(3, 10)
    rope = piece * count
    return Exercise(f"A rope ${_m(rope)}$ feet long is cut into pieces ${_m(piece)}$ feet long. "
                    "How many pieces are there?", Number(count),
                    hints=["How many pieces fit: divide, as improper fractions."],
                    solution=f"${_f(rope)} \\div {_f(piece)} = {_f(rope)} \\cdot {_f(1 / piece)} "
                             f"= {count}$ pieces.", skill="mixed problems")


def evaluate_a_complex_fraction(rng):
    a = Fraction(1, rng.choice((2, 3, 4)))
    b = Fraction(1, rng.choice((5, 6, 8)))
    value = (a + b) / (a - b)
    return Exercise(f"Evaluate $\\frac{{a + b}}{{a - b}}$ when $a = {_f(a)}$ and $b = {_f(b)}$.",
                    Number(value, form="simplest"),
                    hints=["Find $a + b$ and $a - b$ with the LCD.", "Then divide."],
                    solution=f"$\\frac{{{_f(a + b)}}}{{{_f(a - b)}}} = {_f(value)}$",
                    skill="mixed problems")
