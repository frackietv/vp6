"""Exercises for the Chapter 5 review: makers from each section's exercises.py (loaded
from the folders beside this one), then problems that mix the sections."""

from fractions import Fraction
from pathlib import Path

from vp6edu.answers import Exercise, Number, load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4, _s5, _s6, _s7 = (load_exercises(_CHAPTER / section / "exercises.py")
                                     for section in ("5.1", "5.2", "5.3", "5.4", "5.5", "5.6",
                                                     "5.7"))


def _text(q):
    places = 0
    while (q * 10 ** places).denominator != 1:
        places += 1
    scaled = abs(q) * 10 ** places
    whole, part = divmod(int(scaled), 10 ** places)
    return ("-" if q < 0 else "") + f"{whole}" + (f".{part:0{places}d}" if places else "")


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def decimals_as_fractions(rng):
    return _from(_s1.decimal_to_a_fraction, rng, "5.1")


def rounding(rng):
    return _from(_s1.round_to_a_place, rng, "5.1")


def multiplying(rng):
    return _from(_s2.multiply_decimals, rng, "5.2")


def dividing(rng):
    return _from(_s2.divide_by_a_decimal, rng, "5.2")


def fractions_as_decimals(rng):
    return _from(_s3.fraction_to_a_decimal, rng, "5.3")


def circles(rng):
    return _from(_s3.area_of_a_circle, rng, "5.3")


def equations(rng):
    return _from(_s4.two_steps, rng, "5.4")


def means(rng):
    return _from(_s5.mean_of_decimals, rng, "5.5")


def medians(rng):
    return _from(_s5.median_of_an_even_count, rng, "5.5")


def unit_prices(rng):
    return _from(_s6.unit_price, rng, "5.6")


def square_roots(rng):
    return _from(_s7.approximate_a_root, rng, "5.7")


def shopping(rng):
    pounds = Fraction(rng.randint(10, 60), 10)
    per_pound = Fraction(rng.randint(80, 400), 100)
    other = Fraction(rng.randint(100, 900), 100)
    raw = pounds * per_pound
    cost = Fraction(int(raw * 100 + Fraction(1, 2)), 100) + other  # (to the cent, half up)
    return Exercise(f"Sam buys {_text(pounds)} pounds of apples at \\${float(per_pound):.2f} a "
                    f"pound and a melon for \\${float(other):.2f}. What does he spend, in dollars "
                    "(to the cent)?", Number(cost, places=2),
                    hints=["Multiply for the apples, round to the cent, then add the melon."],
                    solution=f"${_text(pounds)} \\times {float(per_pound):.2f} = {_text(raw)}$; "
                             f"plus ${float(other):.2f}$: \\${float(cost):.2f}.",
                    skill="mixed problems")


def missing_value(rng):
    values = [Fraction(rng.randint(30, 99), 10) for _ in range(3)]
    mean = Fraction(rng.randint(40, 90), 10)
    fourth = 4 * mean - sum(values)
    return Exercise(f"The mean of four numbers is ${_text(mean)}$. Three of them are " +
                    ", ".join(f"${_text(v)}$" for v in values) + ". What is the fourth?",
                    Number(fourth, form="decimal"),
                    hints=[f"The four add up to $4 \\cdot {_text(mean)} = {_text(4 * mean)}$."],
                    solution=f"${_text(4 * mean)} - {_text(sum(values))} = {_text(fourth)}$",
                    skill="mixed problems")
