"""Exercises for 6.5 Solve Proportions and their Applications: testing proportions,
solving them, problems with rates, and percent proportions."""

import math
from fractions import Fraction

from vp6edu.answers import Choice, Exercise, Number, Solutions


def _f(a, b):
    return f"\\frac{{{a}}}{{{b}}}"


def _q(q):
    """A Fraction in TeX: a whole number, or a fraction."""
    return str(q.numerator) if q.denominator == 1 else _f(q.numerator, q.denominator)


def _ratio(rng):
    a, b = rng.randint(1, 9), rng.randint(2, 12)
    while math.gcd(a, b) != 1 or a == b:
        b += 1
    return a, b


def is_it_a_proportion(rng):
    a, b = _ratio(rng)
    k = rng.randint(2, 9)
    c, d = a * k, b * k + rng.choice([0, 0, 1])
    right = a * d == b * c
    return Exercise(f"Is ${_f(a, b)} = {_f(c, d)}$ a proportion?",
                    Choice("A" if right else "B", ["yes", "no"]),
                    hints=["Compare the cross products."],
                    solution=f"${a} \\cdot {d} = {a * d}$ and ${b} \\cdot {c} = {b * c}$: "
                             f"{'yes' if right else 'no'}.", skill="proportions")


def variable_on_top(rng):
    a, b = _ratio(rng)
    k = rng.randint(2, 12)
    return Exercise(f"Solve: $\\frac{{x}}{{{b * k}}} = {_f(a, b)}$", Solutions([a * k]),
                    hints=[f"Multiply both sides by ${b * k}$."],
                    solution=f"$x = {b * k} \\cdot {_f(a, b)} = {a * k}$", skill="solving")


def variable_below(rng):
    a, b = _ratio(rng)
    k = rng.randint(2, 12)
    return Exercise(f"Solve: $\\frac{{{a * k}}}{{y}} = {_f(a, b)}$", Solutions([b * k], variable="y"),
                    hints=["Set the cross products equal.", f"${a}y = {a * k * b}$."],
                    solution=f"${a}y = {a * k} \\cdot {b} = {a * b * k}$, so $y = {b * k}$.",
                    skill="solving")


def with_a_decimal(rng):
    a, b = _ratio(rng)
    k = Fraction(rng.randint(3, 25), 2)
    return Exercise(f"Solve: $\\frac{{n}}{{{float(b * k):g}}} = {_f(a, b)}$",
                    Solutions([a * k], variable="n"),
                    hints=[f"Multiply both sides by ${float(b * k):g}$."],
                    solution=f"$n = {float(b * k):g} \\cdot {_f(a, b)} = {float(a * k):g}$",
                    skill="solving")


def fuel_needed(rng):
    gallons, mpg = rng.randint(3, 9), rng.randint(20, 40)
    trip = mpg * rng.randint(4, 20)
    return Exercise(f"A car uses {gallons} gallons of fuel to go {gallons * mpg} miles. How many "
                    f"gallons does it need for {trip} miles?",
                    Number(Fraction(gallons * trip, gallons * mpg), form="simplest"),
                    hints=[f"$\\frac{{{gallons}}}{{{gallons * mpg}}} = \\frac{{g}}{{{trip}}}$."],
                    solution=f"$g = {trip} \\cdot {_f(gallons, gallons * mpg)} = "
                             f"{Fraction(trip, mpg)}$ gallons.", skill="applications")


def recipe(rng):
    cups, cookies = rng.randint(2, 5), rng.choice([12, 18, 24, 30, 36])
    wanted = cookies // 6 * rng.randint(2, 12)
    amount = Fraction(cups * wanted, cookies)
    return Exercise(f"A recipe uses {cups} cups of flour for {cookies} cookies. How many cups for "
                    f"{wanted} cookies? (A fraction or a mixed number if it isn't whole.)",
                    Number(amount, form="simplest"),
                    hints=[f"$\\frac{{{cups}}}{{{cookies}}} = \\frac{{c}}{{{wanted}}}$."],
                    solution=f"$c = {wanted} \\cdot {_f(cups, cookies)} = {_q(amount)}$ cups.",
                    skill="applications")


def map_scale(rng):
    cm, km = 1, rng.choice([5, 10, 20, 25, 50])
    distance = Fraction(rng.randint(2, 30), 2)
    return Exercise(f"On a map, {cm} cm stands for {km} km. Two towns are {float(distance):g} cm "
                    "apart on the map. How many kilometres apart are they?",
                    Number(distance * km, form="decimal"),
                    hints=[f"$\\frac{{1}}{{{km}}} = \\frac{{{float(distance):g}}}{{d}}$."],
                    solution=f"$d = {float(distance):g} \\cdot {km} = {float(distance * km):g}$ km.",
                    skill="applications")


def medicine_dose(rng):
    mg, kg = rng.choice([5, 10, 15]), rng.choice([10, 20])
    weight = kg * rng.randint(1, 5) + rng.choice([0, 5, 10])
    dose = Fraction(mg * weight, kg)
    return Exercise(f"A medicine's dose is {mg} mg for every {kg} kg of a patient's weight. What "
                    f"is the dose for a {weight} kg patient, in mg?",
                    Number(dose, form="decimal"),
                    hints=[f"$\\frac{{{mg}}}{{{kg}}} = \\frac{{m}}{{{weight}}}$."],
                    solution=f"$m = {weight} \\cdot {_f(mg, kg)} = {float(dose):g}$ mg.",
                    skill="applications")


def percent_proportion_amount(rng):
    p, base = rng.choice([10, 15, 20, 25, 30, 40, 45, 60, 75]), rng.randint(2, 30) * 20
    return Exercise(f"Use a proportion: what number is ${p}\\%$ of ${base}$?",
                    Number(Fraction(p * base, 100), form="decimal"),
                    hints=[f"$\\frac{{n}}{{{base}}} = \\frac{{{p}}}{{100}}$."],
                    solution=f"$n = {base} \\cdot \\frac{{{p}}}{{100}} = "
                             f"{float(Fraction(p * base, 100)):g}$", skill="percent proportions")


def percent_proportion_base(rng):
    p, base = rng.choice([12, 20, 25, 36, 40, 60, 75, 80]), rng.randint(2, 30) * 25
    amount = Fraction(p * base, 100)
    return Exercise(f"Use a proportion: ${float(amount):g}$ is ${p}\\%$ of what number?",
                    Number(base),
                    hints=[f"$\\frac{{{float(amount):g}}}{{b}} = \\frac{{{p}}}{{100}}$: cross "
                           "products."],
                    solution=f"${p}b = {float(amount * 100):g}$, so $b = {base}$.",
                    skill="percent proportions")


def percent_proportion_percent(rng):
    base = rng.choice([16, 20, 25, 40, 48, 50, 80, 200])
    p = Fraction(rng.choice([n for n in range(1, base) if (Fraction(n, base) * 1000).denominator
                             == 1]), base)
    return Exercise(f"Use a proportion: what percent of ${base}$ is ${p * base}$?",
                    Number(p, form="percent"),
                    hints=[f"$\\frac{{{p * base}}}{{{base}}} = \\frac{{p}}{{100}}$."],
                    solution=f"$p = 100 \\cdot \\frac{{{p * base}}}{{{base}}} = "
                             f"{float(p * 100):g}$, so ${float(p * 100):g}\\%$.",
                    skill="percent proportions")
