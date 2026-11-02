"""Exercises for 8.2 Solve Equations Using the Division and Multiplication Properties
of Equality: dividing, multiplying, reciprocals, −x, decimals, and simplifying first."""

import math
from fractions import Fraction

from vp6edu.answers import Exercise, Number, Solutions


def _f(q):
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return f"{'-' if q < 0 else ''}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def _p(q):
    return f"\\left({_f(q)}\\right)" if q < 0 else _f(q)


def _signed(rng, low, high):
    return rng.choice([1, -1]) * rng.randint(low, high)


def divide_both_sides(rng):
    a, x = _signed(rng, 2, 15), _signed(rng, 1, 12)
    letter = rng.choice("ykn")
    return Exercise(f"Solve: ${a}{letter} = {a * x}$", Solutions([x], variable=letter,
                    mistakes={f"{letter} = {-x}": "Divide by the coefficient, sign and all."}),
                    hints=[f"Divide both sides by ${a}$."],
                    solution=f"${letter} = \\frac{{{a * x}}}{{{a}}} = {x}$",
                    skill="the division property")


def multiply_both_sides(rng):
    a, c = _signed(rng, 2, 9), _signed(rng, 1, 12)
    return Exercise(f"Solve: $\\frac{{m}}{{{a}}} = {c}$", Solutions([a * c], variable="m"),
                    hints=[f"Multiply both sides by ${a}$."],
                    solution=f"$m = {c} \\cdot {_p(a)} = {a * c}$",
                    skill="the multiplication property")


def multiply_by_the_reciprocal(rng):
    b = rng.choice((3, 4, 5, 7, 8, 9))
    a = rng.choice([n for n in range(2, b) if math.gcd(n, b) == 1] or [1])
    k = Fraction(a, b) * rng.choice([1, -1])
    x = b * _signed(rng, 1, 9)
    return Exercise(f"Solve: ${_f(k)}x = {_f(k * x)}$", Solutions([x], mistakes={
                        f"x = {k * k * x}": "Multiply by the reciprocal, not the fraction itself."}),
                    hints=[f"Multiply both sides by the reciprocal, ${_f(1 / k)}$."],
                    solution=f"$x = {_f(k * x)} \\cdot {_p(1 / k)} = {x}$",
                    skill="reciprocals")


def opposite_of_the_variable(rng):
    n = _signed(rng, 2, 50)
    letter = rng.choice("xyp")
    return Exercise(f"Solve: $-{letter} = {n}$", Solutions([-n], variable=letter),
                    hints=["Divide (or multiply) both sides by $-1$."],
                    solution=f"${letter} = {-n}$", skill="the division property")


def decimal_coefficient(rng):
    a = Fraction(rng.randint(2, 30), 10)
    x = Fraction(_signed(rng, 1, 40), rng.choice([1, 2, 4]))
    return Exercise(f"Solve: ${float(a):g}p = {float(a * x):g}$", Solutions([x], variable="p"),
                    hints=[f"Divide both sides by ${float(a):g}$."],
                    solution=f"$p = {float(a * x):g} \\div {float(a):g} = {float(x):g}$",
                    skill="decimals")


def fraction_equals_a_fraction(rng):
    k = Fraction(rng.randint(1, 5), rng.randint(6, 9)) * rng.choice([1, -1])
    x = Fraction(rng.randint(1, 9), rng.randint(2, 9))
    return Exercise(f"Solve: ${_f(k)}y = {_f(k * x)}$", Solutions([x], variable="y"),
                    hints=[f"Multiply both sides by ${_f(1 / k)}$."],
                    solution=f"$y = {_f(k * x)} \\cdot {_p(1 / k)} = {_f(x)}$",
                    skill="reciprocals")


def combine_then_divide(rng):
    a, b = rng.randint(2, 12), rng.randint(2, 12)
    while a == b:
        b += 1
    x = _signed(rng, 1, 10)
    return Exercise(f"Solve: ${a}m - {b}m = {(a - b) * x}$", Solutions([x], variable="m"),
                    hints=[f"Combine like terms: ${a - b}m$.", f"Then divide by ${a - b}$."],
                    solution=f"${a - b}m = {(a - b) * x}$, so $m = {x}$.",
                    skill="simplifying first")


def three_like_terms(rng):
    a, b, c = rng.randint(2, 9), rng.randint(2, 9), rng.randint(1, 9)
    if a + b == c:  # (the y terms would cancel)
        c += 1
    k = a + b - c
    x = _signed(rng, 1, 9)
    return Exercise(f"Solve: ${a}y + {b}y - {c}y = {k * x}$", Solutions([x], variable="y"),
                    hints=[f"Combine: ${a} + {b} - {c} = {k}$."],
                    solution=f"${k}y = {k * x}$, so $y = {x}$.", skill="simplifying first")


def translate_a_product(rng):
    a, x = _signed(rng, 2, 12), _signed(rng, 2, 12)
    return Exercise(f"Translate and solve: *the product of {a} and n is {a * x}*.",
                    Solutions([x], variable="n"),
                    hints=[f"${a}n = {a * x}$."],
                    solution=f"$n = {x}$", skill="translating")


def translate_a_quotient(rng):
    a, c = rng.randint(2, 9), _signed(rng, 2, 12)
    return Exercise(f"Translate and solve: *the quotient of q and {a} is {c}*.",
                    Solutions([a * c], variable="q"),
                    hints=[f"$\\frac{{q}}{{{a}}} = {c}$."],
                    solution=f"$q = {a * c}$", skill="translating")


def tickets(rng):
    price, count = rng.randint(5, 25), rng.randint(3, 40)
    return Exercise(f"A group's tickets cost \\${price} each, \\${price * count} in all. Solve "
                    f"${price}t = {price * count}$ for the number of tickets $t$.",
                    Number(count),
                    hints=[f"Divide both sides by ${price}$."],
                    solution=f"$t = {price * count} \\div {price} = {count}$",
                    skill="applications")
