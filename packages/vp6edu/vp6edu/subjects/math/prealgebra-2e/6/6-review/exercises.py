"""Exercises for the Chapter 6 review: makers from each section's exercises.py (loaded
from the folders beside this one), then problems that mix the sections."""

from fractions import Fraction
from pathlib import Path

from vp6edu.answers import Exercise, Number, load_exercises

_CHAPTER = Path(__file__).resolve().parent.parent
_s1, _s2, _s3, _s4, _s5 = (load_exercises(_CHAPTER / section / "exercises.py")
                           for section in ("6.1", "6.2", "6.3", "6.4", "6.5"))


def _money(q):
    cents = int(q * 100 + Fraction(1, 2))
    return f"{cents // 100:,}.{cents % 100:02d}"


def _from(maker, rng, section):
    exercise = maker(rng)
    exercise.skill = f"{exercise.skill or maker.__name__.replace('_', ' ')} ({section})"
    return exercise


def percents_as_fractions(rng):
    return _from(_s1.percent_to_a_fraction, rng, "6.1")


def fractions_as_percents(rng):
    return _from(_s1.fraction_to_a_percent, rng, "6.1")


def decimals_as_percents(rng):
    return _from(_s1.decimal_to_a_percent, rng, "6.1")


def percent_of_a_number(rng):
    return _from(_s2.find_the_amount, rng, "6.2")


def percent_change(rng):
    return _from(_s2.percent_increase, rng, "6.2")


def sale_prices(rng):
    return _from(_s3.sale_price, rng, "6.3")


def sales_tax(rng):
    return _from(_s3.total_cost, rng, "6.3")


def simple_interest(rng):
    return _from(_s4.interest_earned, rng, "6.4")


def interest_rates(rng):
    return _from(_s4.find_the_rate, rng, "6.4")


def proportions(rng):
    return _from(_s5.variable_below, rng, "6.5")


def rates(rng):
    return _from(_s5.fuel_needed, rng, "6.5")


def discount_then_tax(rng):
    price = Fraction(rng.randint(4, 40) * 10)
    off = Fraction(rng.choice([10, 20, 25, 30, 40, 50]), 100)
    tax = Fraction(rng.choice([5, 6, 7, 8]), 100)
    sale = price * (1 - off)
    total = sale + Fraction(int(sale * tax * 100 + Fraction(1, 2)), 100)
    return Exercise(f"A \\${price} jacket is ${float(off * 100):g}\\%$ off, then a "
                    f"${float(tax * 100):g}\\%$ sales tax is added. What is the final price, in "
                    "dollars?", Number(total, places=2),
                    hints=["First the sale price.", "Then the tax on the sale price."],
                    solution=f"Sale price \\${_money(sale)}; tax \\${_money(total - sale)}; total "
                             f"\\${_money(total)}.", skill="mixed problems")


def sales_needed(rng):
    rate = Fraction(rng.choice([2, 4, 5, 8, 10]), 100)
    goal = rng.randint(4, 30) * 100
    return Exercise(f"Lin earns a ${float(rate * 100):g}\\%$ commission and wants to earn "
                    f"\\${goal:,} this month. How many dollars of sales does she need?",
                    Number(goal / rate),
                    hints=[f"${goal} = {float(rate):g}s$: solve for $s$."],
                    solution=f"$s = {goal} \\div {float(rate):g} = "
                             f"{int(goal / rate):,}$".replace(",", "{,}"),
                    skill="mixed problems")
