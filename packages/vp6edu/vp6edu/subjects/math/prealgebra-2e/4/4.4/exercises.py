"""Exercises for 4.4 Add and Subtract Fractions with Common Denominators: sums and
differences, with negatives, variables and three fractions, and problems in words."""

from fractions import Fraction

from vp6edu.answers import Exercise, Expression, Number


def _f(q):
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return f"{'-' if q < 0 else ''}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def _over(a, c):
    """a/c written as it is, unsimplified."""
    return f"{'-' if a < 0 else ''}\\frac{{{abs(a)}}}{{{c}}}"


def _paren(a, c):
    return f"\\left({_over(a, c)}\\right)" if a < 0 else _over(a, c)


def add_with_a_common_denominator(rng):
    c = rng.randint(3, 15)
    a, b = rng.randint(1, c - 1), rng.randint(1, c - 1)
    return Exercise(f"Add: ${_over(a, c)} + {_over(b, c)}$",
                    Number(Fraction(a + b, c), form="simplest",
                           mistakes={f"{a + b}/{2 * c}": "Keep the denominator: add only the "
                                                         "numerators."}),
                    hints=["Add the numerators; keep the denominator.", "Then simplify."],
                    solution=f"$\\frac{{{a} + {b}}}{{{c}}} = {_over(a + b, c)} = "
                             f"{_f(Fraction(a + b, c))}$", skill="adding")


def add_that_simplifies(rng):
    c = rng.choice([6, 8, 10, 12, 14, 15, 16, 18, 20])
    total = rng.choice([d for d in range(2, c) if c % d == 0 or (c % 2 == 0 and d % 2 == 0)])
    a = rng.randint(1, total - 1)
    return Exercise(f"Add: ${_over(a, c)} + {_over(total - a, c)}$",
                    Number(Fraction(total, c), form="simplest"),
                    hints=["Add the numerators, then simplify the fraction."],
                    solution=f"${_over(total, c)} = {_f(Fraction(total, c))}$", skill="adding")


def add_negatives(rng):
    c = rng.randint(3, 12)
    a, b = -rng.randint(1, c - 1), -rng.randint(1, c - 1)
    return Exercise(f"Add: ${_over(a, c)} + {_paren(b, c)}$",
                    Number(Fraction(a + b, c), form="simplest"),
                    hints=["Same signs: add the numerators, keep the sign."],
                    solution=f"${_over(a + b, c)} = {_f(Fraction(a + b, c))}$",
                    skill="adding")


def add_with_variables(rng):
    c = rng.randint(3, 12)
    a, b = rng.randint(1, 9), rng.randint(1, 9)
    letter = rng.choice("xyn")
    return Exercise(f"Add: $\\frac{{{a}{letter}}}{{{c}}} + \\frac{{{b}{letter}}}{{{c}}}$",
                    Expression(f"{a + b}{letter}/{c}"),
                    hints=["The numerators are like terms: add them."],
                    solution=f"$\\frac{{{a + b}{letter}}}{{{c}}}$", skill="adding")


def subtract_with_a_common_denominator(rng):
    c = rng.randint(3, 15)
    b = rng.randint(1, c - 2)
    a = rng.randint(b + 1, c - 1)
    return Exercise(f"Subtract: ${_over(a, c)} - {_over(b, c)}$",
                    Number(Fraction(a - b, c), form="simplest"),
                    hints=["Subtract the numerators; keep the denominator."],
                    solution=f"${_over(a - b, c)} = {_f(Fraction(a - b, c))}$",
                    skill="subtracting")


def subtract_to_a_negative(rng):
    c = rng.randint(4, 15)
    a = rng.randint(1, c - 2)
    b = rng.randint(a + 1, c - 1)
    return Exercise(f"Subtract: ${_over(a, c)} - {_over(b, c)}$",
                    Number(Fraction(a - b, c), form="simplest",
                           mistakes={str(Fraction(b - a, c)): "Check the sign: you take away "
                                                              "more than you have."}),
                    hints=[f"${a} - {b}$ is negative."],
                    solution=f"${_over(a - b, c)} = {_f(Fraction(a - b, c))}$",
                    skill="subtracting")


def subtract_a_negative(rng):
    c = rng.randint(3, 12)
    a, b = rng.randint(1, c - 1), -rng.randint(1, c - 1)
    return Exercise(f"Subtract: ${_over(a, c)} - {_paren(b, c)}$",
                    Number(Fraction(a - b, c), form="simplest"),
                    hints=["Subtracting a negative adds its opposite."],
                    solution=f"${_over(a, c)} + {_over(-b, c)} = {_f(Fraction(a - b, c))}$",
                    skill="subtracting")


def three_fractions(rng):
    c = rng.randint(5, 15)
    a, b, d = rng.randint(1, c - 1), rng.randint(1, c - 1), rng.randint(1, c - 1)
    return Exercise(f"Simplify: ${_over(a, c)} - {_over(b, c)} + {_over(d, c)}$",
                    Number(Fraction(a - b + d, c), form="simplest"),
                    hints=["Work left to right on the numerators."],
                    solution=f"$\\frac{{{a} - {b} + {d}}}{{{c}}} = {_f(Fraction(a - b + d, c))}$",
                    skill="several fractions")


def whole_minus_a_fraction(rng):
    c = rng.randint(3, 12)
    a = rng.randint(1, c - 1)
    return Exercise(f"Subtract: $1 - {_over(a, c)}$", Number(Fraction(c - a, c), form="simplest"),
                    hints=[f"Write $1$ as ${_over(c, c)}$."],
                    solution=f"${_over(c, c)} - {_over(a, c)} = {_f(Fraction(c - a, c))}$",
                    skill="subtracting")


def pizza_eaten(rng):
    c = rng.choice([6, 8, 10, 12])
    a = rng.randint(1, c // 2)
    b = rng.randint(1, c - a - 1)
    return Exercise(f"Ari eats ${_over(a, c)}$ of a pizza and Bea eats ${_over(b, c)}$ of it. What "
                    "fraction of the pizza did they eat together?",
                    Number(Fraction(a + b, c), form="simplest"),
                    hints=["Together means add."],
                    solution=f"${_over(a + b, c)} = {_f(Fraction(a + b, c))}$",
                    skill="word problems")


def paint_left(rng):
    c = rng.choice([4, 5, 8, 10])
    used = rng.randint(1, c - 1)
    return Exercise(f"A can of paint is full. A painter uses ${_over(used, c)}$ of it. What "
                    "fraction of the can is left?", Number(Fraction(c - used, c),
                                                           form="simplest"),
                    hints=[f"The full can is ${_over(c, c)}$."],
                    solution=f"${_over(c, c)} - {_over(used, c)} = {_f(Fraction(c - used, c))}$",
                    skill="word problems")
