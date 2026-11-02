"""Exercises for 4.7 Solve Equations with Fractions: checking solutions, adding and
subtracting, dividing, multiplying by the reciprocal, translating and problems."""

import math
from fractions import Fraction

from vp6edu.answers import Choice, Exercise, Number, Solutions


def _f(q):
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return f"{'-' if q < 0 else ''}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def _paren(q):
    return f"\\left({_f(q)}\\right)" if q < 0 else _f(q)


def _fraction(rng, signed=False):
    b = rng.choice((2, 3, 4, 5, 6, 8, 9, 10, 12))
    q = Fraction(rng.choice([n for n in range(1, b) if math.gcd(n, b) == 1]), b)
    return -q if signed and rng.random() < 0.4 else q


def is_it_a_solution(rng):
    x, a = _fraction(rng), _fraction(rng)
    candidate = x if rng.random() < 0.5 else x + Fraction(1, x.denominator)
    right = candidate == x
    return Exercise(f"Is ${_f(candidate)}$ a solution of $y + {_f(a)} = {_f(x + a)}$?",
                    Choice("A" if right else "B", ["yes", "no"]),
                    hints=[f"Work out ${_f(candidate)} + {_f(a)}$ with the LCD."],
                    solution=f"${_f(candidate)} + {_f(a)} = {_f(candidate + a)}$: "
                             f"{'yes' if right else 'no'}.", skill="checking solutions")


def subtract_a_fraction(rng):
    x, a = _fraction(rng, True), _fraction(rng)
    return Exercise(f"Solve: $n + {_f(a)} = {_f(x + a)}$", Solutions([x], variable="n"),
                    hints=[f"Subtract ${_f(a)}$ from both sides, with the LCD."],
                    solution=f"$n = {_f(x + a)} - {_f(a)} = {_f(x)}$",
                    skill="the subtraction property")


def add_a_fraction(rng):
    x, a = _fraction(rng, True), _fraction(rng)
    return Exercise(f"Solve: $a - {_f(a)} = {_f(x - a)}$", Solutions([x], variable="a"),
                    hints=[f"Add ${_f(a)}$ to both sides."],
                    solution=f"$a = {_f(x - a)} + {_f(a)} = {_f(x)}$",
                    skill="the addition property")


def multiply_to_undo_a_division(rng):
    b, c = rng.randint(2, 9), rng.choice([1, -1]) * rng.randint(2, 15)
    return Exercise(f"Solve: $\\frac{{x}}{{{b}}} = {c}$", Solutions([b * c]),
                    hints=[f"Multiply both sides by ${b}$."],
                    solution=f"$x = {c} \\cdot {b} = {b * c}$", skill="the multiplication property")


def divide_by_a_negative(rng):
    b, c = rng.randint(2, 9), rng.randint(2, 12)
    return Exercise(f"Solve: $\\frac{{m}}{{-{b}}} = {c}$", Solutions([-b * c], variable="m"),
                    hints=[f"Multiply both sides by $-{b}$."],
                    solution=f"$m = {c}(-{b}) = {-b * c}$", skill="the multiplication property")


def multiply_by_the_reciprocal(rng):
    k = _fraction(rng)
    if k.numerator == 1:
        k = Fraction(k.denominator - 1, k.denominator) if k.denominator > 2 else Fraction(3, 2)
    x = k.denominator * rng.randint(1, 9) * rng.choice([1, -1])
    return Exercise(f"Solve: ${_f(k)}x = {_f(k * x)}$", Solutions([x], mistakes={
                        f"x = {k * k * x}": "Multiply by the reciprocal, not the fraction itself."}),
                    hints=[f"Multiply both sides by the reciprocal of ${_f(k)}$, ${_f(1 / k)}$."],
                    solution=f"$x = {_f(k * x)} \\cdot {_f(1 / k)} = {x}$",
                    skill="multiplying by the reciprocal")


def fraction_equals_a_fraction(rng):
    k, x = _fraction(rng, True), _fraction(rng, True)
    return Exercise(f"Solve: ${_f(k)}y = {_f(k * x)}$", Solutions([x], variable="y"),
                    hints=[f"Multiply both sides by ${_f(1 / k)}$."],
                    solution=f"$y = {_f(k * x)} \\cdot {_paren(1 / k)} = {_f(x)}$",
                    skill="multiplying by the reciprocal")


def opposite_of_the_variable(rng):
    x = _fraction(rng, True)
    return Exercise(f"Solve: $-x = {_f(x)}$", Solutions([-x]),
                    hints=["Multiply (or divide) both sides by $-1$."],
                    solution=f"$x = {_f(-x)}$", skill="the multiplication property")


def translate_a_fraction_of(rng):
    k = Fraction(rng.randint(1, 4), 5) if rng.random() < 0.5 else Fraction(rng.choice((1, 2)), 3)
    n = k.denominator * rng.randint(2, 12)
    names = {1: "one", 2: "two", 3: "three", 4: "four"}
    parts = {3: "third", 5: "fifth"}[k.denominator] + ("s" if k.numerator > 1 else "")
    return Exercise(f"Translate and solve: *{names[k.numerator]}-{parts} of a number is "
                    f"{k * n}*. What is the number?", Solutions([n], variable="n"),
                    hints=[f"${_f(k)}n = {k * n}$.", f"Multiply both sides by ${_f(1 / k)}$."],
                    solution=f"${_f(k)}n = {k * n}$, so $n = {k * n} \\cdot {_f(1 / k)} = {n}$.",
                    skill="translating and solving")


def translate_a_quotient(rng):
    b, c = rng.randint(2, 9), rng.choice([1, -1]) * rng.randint(2, 12)
    return Exercise(f"Translate and solve: *the quotient of p and {b} is {c}*.",
                    Solutions([b * c], variable="p"),
                    hints=[f"$\\frac{{p}}{{{b}}} = {c}$."],
                    solution=f"$p = {c} \\cdot {b} = {b * c}$", skill="translating and solving")


def club_members(rng):
    k = rng.choice([Fraction(3, 4), Fraction(2, 3), Fraction(3, 5), Fraction(5, 6)])
    total = k.denominator * rng.randint(3, 10)
    came = k * total
    return Exercise(f"${_f(k)}$ of the members of a club, {came} people, came to a meeting. How "
                    "many members does the club have?", Number(total),
                    hints=[f"${_f(k)}m = {came}$: solve for $m$."],
                    solution=f"$m = {came} \\cdot {_f(1 / k)} = {total}$ members.",
                    skill="word problems")


def recipe_scaled(rng):
    k = rng.choice([Fraction(1, 2), Fraction(1, 3), Fraction(3, 4), Fraction(2, 3)])
    cups = k.denominator * rng.randint(1, 6)
    return Exercise(f"${_f(k)}$ of a bag of rice is {k * cups} cups. How many cups does a full "
                    "bag hold?", Number(cups),
                    hints=[f"${_f(k)}b = {k * cups}$."],
                    solution=f"$b = {k * cups} \\cdot {_f(1 / k)} = {cups}$ cups.",
                    skill="word problems")
